import { useRef, useState } from 'react'
import { Upload, ImagePlus, Camera, X, RefreshCw, AlertCircle } from 'lucide-react'
const ACCEPTED = ['image/jpeg','image/png']
export default function ImageUploader({file,onFileChange,disabled=false}){
  const inputRef=useRef(null), videoRef=useRef(null), streamRef=useRef(null)
  const [dragging,setDragging]=useState(false),[cameraOpen,setCameraOpen]=useState(false),[cameraError,setCameraError]=useState('')
  const [fileError,setFileError]=useState('')
  const validate=(next)=>{setFileError('');if(!next)return;if(!ACCEPTED.includes(next.type)){setFileError('Unsupported format. Please choose a JPG, JPEG or PNG image.');return}if(next.size>10*1024*1024){setFileError('Image is larger than 10 MB. Please choose a smaller file.');return}onFileChange(next)}
  const stopCamera=()=>{streamRef.current?.getTracks().forEach(track=>track.stop());streamRef.current=null;setCameraOpen(false)}
  const startCamera=async()=>{setCameraError('');try{const stream=await navigator.mediaDevices.getUserMedia({video:{facingMode:'environment'},audio:false});streamRef.current=stream;setCameraOpen(true);requestAnimationFrame(()=>{if(videoRef.current){videoRef.current.srcObject=stream;videoRef.current.play().catch(()=>{})}})}catch{setCameraError('Camera permission was denied or no camera is available. You can upload an image instead.')}}
  const capture=()=>{const video=videoRef.current;if(!video||!video.videoWidth)return;const canvas=document.createElement('canvas');canvas.width=video.videoWidth;canvas.height=video.videoHeight;canvas.getContext('2d').drawImage(video,0,0);canvas.toBlob(blob=>{if(blob){validate(new File([blob],`wheat-capture-${Date.now()}.jpg`,{type:'image/jpeg'}));stopCamera()}},'image/jpeg',.92)}
  return <div className="uploader-wrap">
    {cameraOpen?<div className="camera-stage"><video ref={videoRef} playsInline muted/><div className="camera-actions"><button className="button button-light" onClick={stopCamera}>Cancel</button><button className="button button-primary" onClick={capture}><Camera size={17}/> Capture image</button></div></div>:file?<div className="image-preview"><img src={URL.createObjectURL(file)} alt="Selected wheat leaf preview"/><div className="preview-info"><b>{file.name}</b><span>{(file.size/1024).toFixed(0)} KB · Ready for analysis</span></div><div className="preview-actions"><button className="icon-button" title="Replace image" onClick={()=>inputRef.current?.click()}><RefreshCw size={17}/></button><button className="icon-button danger" title="Remove image" onClick={()=>{onFileChange(null);setFileError('')}}><X size={18}/></button></div></div>:<div className={`dropzone ${dragging?'dragging':''}`} onDragOver={e=>{e.preventDefault();setDragging(true)}} onDragLeave={()=>setDragging(false)} onDrop={e=>{e.preventDefault();setDragging(false);validate(e.dataTransfer.files?.[0])}}>
      <div className="upload-symbol"><ImagePlus size={25}/></div><h3>Drop a wheat leaf image here</h3><p>Choose a clear, well-lit photo of the affected leaf.</p><button className="button button-dark" onClick={()=>inputRef.current?.click()}><Upload size={16}/> Browse image</button><span className="file-hint">JPG, JPEG or PNG · Maximum 10 MB</span>
    </div>}
    <input ref={inputRef} hidden type="file" accept="image/jpeg,image/png,.jpg,.jpeg,.png" onChange={e=>{validate(e.target.files?.[0]);e.target.value=''}}/>
    {!cameraOpen&&<div className="uploader-bottom"><span><span className="format-dot"/> Image input</span><button className="text-button" onClick={startCamera} disabled={disabled}><Camera size={16}/> Use camera</button></div>}
    {(fileError||cameraError)&&<div className="inline-error"><AlertCircle size={16}/>{fileError||cameraError}</div>}
  </div>
}
