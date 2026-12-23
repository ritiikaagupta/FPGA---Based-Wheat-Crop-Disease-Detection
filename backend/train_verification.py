
from pathlib import Path
import json
import numpy as np
import tensorflow as tf

from sklearn.utils.class_weight import compute_class_weight
from sklearn.metrics import confusion_matrix, classification_report

# ==========================================
# 1. PROJECT DIRECTORIES
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATASET_DIR = (
    BASE_DIR / "datasets" / "not_wheat"
    / "non_wheat" / "processed"
)

MODEL_DIR = BASE_DIR / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. TRAINING CONFIGURATION
# ==========================================

IMAGE_SIZE = (224, 224)
BATCH_SIZE = 16
EPOCHS = 15
SEED = 42

WHEAT_CLASSES = {
    "Wheat___Brown_Rust",
    "Wheat___healthy",
    "Wheat___Yellow_Rust",
}

IMAGE_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".bmp", ".webp"
}


print("TensorFlow version:", tf.__version__)
print("Dataset directory:", DATASET_DIR)
print("Model directory:", MODEL_DIR)


# ==========================================
# 3. DATASET LOADING FUNCTION
# ==========================================


def load_dataset(split):

    split_dir = DATASET_DIR / split

    if not split_dir.exists():
        raise FileNotFoundError(
            f"Dataset split not found: {split_dir}"
        )

    image_paths = []
    labels = []

    for category_dir in sorted(split_dir.iterdir()):

        if not category_dir.is_dir():
            continue

        category = category_dir.name

        if category == "Invalid":
            continue

        label = 1 if category in WHEAT_CLASSES else 0

        for image_path in category_dir.rglob("*"):

            if (
                image_path.is_file()
                and image_path.suffix.lower() in IMAGE_EXTENSIONS
            ):
                image_paths.append(str(image_path))
                labels.append(label)

    if not image_paths:
        raise ValueError(f"No images found in {split}")

    dataset = tf.data.Dataset.from_tensor_slices(
        (image_paths, labels)
    )

    def preprocess_image(path, label):

        image = tf.io.read_file(path)

        image = tf.io.decode_image(
            image,
            channels=3,
            expand_animations=False
        )

        image.set_shape([None, None, 3])

        image = tf.image.resize(image, IMAGE_SIZE)

        image = image / 255.0

        return image, tf.cast(label, tf.float32)

    dataset = dataset.map(
        preprocess_image,
        num_parallel_calls=tf.data.AUTOTUNE
    )

    if split == "train":
        dataset = dataset.shuffle(
            buffer_size=2000,
            seed=SEED,
            reshuffle_each_iteration=True
        )

    dataset = dataset.batch(BATCH_SIZE)

    dataset = dataset.prefetch(tf.data.AUTOTUNE)

    return dataset, np.array(labels, dtype=np.int32)


# ==========================================
# 4. LOAD TRAINING DATASET
# ==========================================

print("\nPreparing training dataset...")

train_dataset, y_train = load_dataset("train")

print("Training images:", len(y_train))
print("Training batches:", len(train_dataset))
print("Wheat images:", np.sum(y_train == 1))
print("Non-wheat images:", np.sum(y_train == 0))


# ==========================================
# 5. LOAD VALIDATION DATASET
# ==========================================

print("\nPreparing validation dataset...")

val_dataset, y_val = load_dataset("val")

print("Validation images:", len(y_val))
print("Wheat images:", np.sum(y_val == 1))
print("Non-wheat images:", np.sum(y_val == 0))


# ==========================================
# 6. LOAD TEST DATASET
# ==========================================

print("\nPreparing test dataset...")

test_dataset, y_test = load_dataset("test")

print("Test images:", len(y_test))
print("Wheat images:", np.sum(y_test == 1))
print("Non-wheat images:", np.sum(y_test == 0))


# ==========================================
# 7. CALCULATE CLASS WEIGHTS
# ==========================================

classes = np.array([0, 1])

weights = compute_class_weight(
    class_weight="balanced",
    classes=classes,
    y=y_train
)

class_weights = {
    int(class_id): float(weight)
    for class_id, weight in zip(classes, weights)
}

print("\nClass weights:", class_weights)


print("\nDataset preparation completed successfully!")

# ==========================================
# 8. BUILD BINARY CNN MODEL
# ==========================================

model = tf.keras.Sequential([

    tf.keras.layers.Input(shape=(224, 224, 3)),

    # First convolution block
    tf.keras.layers.Conv2D(
        32, (3, 3), activation="relu"
    ),
    tf.keras.layers.MaxPooling2D((2, 2)),

    # Second convolution block
    tf.keras.layers.Conv2D(
        64, (3, 3), activation="relu"
    ),
    tf.keras.layers.MaxPooling2D((2, 2)),

    # Third convolution block
    tf.keras.layers.Conv2D(
        128, (3, 3), activation="relu"
    ),
    tf.keras.layers.MaxPooling2D((2, 2)),

    # Classification layers
   tf.keras.layers.GlobalAveragePooling2D(),

tf.keras.layers.Dense(
    128, activation="relu"
),

    tf.keras.layers.Dropout(0.5),

    # Binary output
    tf.keras.layers.Dense(
        1, activation="sigmoid"
    )
])


print("\nCNN model architecture:")

model.summary()

# ==========================================
# 9. COMPILE CNN MODEL
# ==========================================

model.compile(
    optimizer=tf.keras.optimizers.Adam(
        learning_rate=0.001
    ),

    loss="binary_crossentropy",

    metrics=[
        "accuracy",
        tf.keras.metrics.Precision(name="precision"),
        tf.keras.metrics.Recall(name="recall"),
        tf.keras.metrics.AUC(name="auc")
    ]
)

print("\nCNN model compiled successfully!")


# ==========================================
# 10. TRAIN CNN MODEL
# ==========================================

# ==========================================
# 10. EARLY STOPPING
# ==========================================

early_stopping = tf.keras.callbacks.EarlyStopping(
    monitor="val_loss",
    patience=3,
    restore_best_weights=True
)

history = model.fit(
    train_dataset,
    validation_data=val_dataset,
    epochs=EPOCHS,
    class_weight=class_weights,
    callbacks=[early_stopping]
)

print("\nCNN training completed!")


# ==========================================
# 11. SAVE TRAINED MODEL
# ==========================================

MODEL_PATH = MODEL_DIR / "wheat_verification.keras"

model.save(MODEL_PATH)

print("\nTrained model saved successfully!")
print("Model location:", MODEL_PATH)


# ==========================================
# 12. EVALUATE MODEL ON TEST DATA
# ==========================================

print("\nEvaluating model on test dataset...")

test_results = model.evaluate(
    test_dataset,
    verbose=1
)

print("\nTEST RESULTS")

for metric_name, metric_value in zip(
    model.metrics_names,
    test_results
):
    print(f"{metric_name}: {metric_value:.4f}")


# ==========================================
# 13. CONFUSION MATRIX AND CLASSIFICATION REPORT
# ==========================================

print("\nGenerating predictions on test dataset...")

y_prob = model.predict(test_dataset)

y_pred = (y_prob.flatten() >= 0.5).astype(int)

print("\nCONFUSION MATRIX")

cm = confusion_matrix(y_test, y_pred)

print(cm)

print("\nCLASSIFICATION REPORT")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=["Non-wheat", "Wheat"],
        zero_division=0
    )
)
