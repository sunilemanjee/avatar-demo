# Avatar Speech-Video Synchronization Troubleshooting Guide

## Overview
This guide addresses the lag between avatar speech and video synchronization in the Azure Cognitive Services Speech SDK Avatar application.

## Common Causes of Lag

### 1. WebRTC Video Buffering
- **Issue**: Video stream has inherent buffering causing delays
- **Solution**: Optimized WebRTC settings and reduced buffering

### 2. Audio-Video Stream Synchronization
- **Issue**: Audio and video streams not perfectly synchronized
- **Solution**: Added automatic synchronization and monitoring

### 3. Network Latency
- **Issue**: WebRTC connections introducing delays
- **Solution**: Optimized ICE settings and connection handling

### 4. Browser Video Processing
- **Issue**: Browser video rendering adding latency
- **Solution**: Hardware acceleration and optimized rendering

## Implemented Optimizations

### Frontend Optimizations (basic.js & chat.js)

#### WebRTC Connection Optimizations
```javascript
// Low-latency WebRTC configuration
let peerConnection = new RTCPeerConnection({
    iceServers: [...],
    iceTransportPolicy: 'relay',
    bundlePolicy: 'max-bundle',
    rtcpMuxPolicy: 'require',
    iceCandidatePoolSize: 0,
    sdpSemantics: 'unified-plan'
})
```

#### Video Element Optimizations
```javascript
// Hardware acceleration and low-latency settings
mediaPlayer.style.transform = 'translateZ(0)'
mediaPlayer.style.willChange = 'transform'
mediaPlayer.style.imageRendering = 'optimizeSpeed'
```

#### Audio-Video Synchronization
```javascript
// Automatic synchronization function
function syncAudioVideo() {
    if (Math.abs(videoElement.currentTime - audioElement.currentTime) > 0.1) {
        videoElement.currentTime = audioElement.currentTime
    }
}
```

#### Latency Monitoring
```javascript
// Continuous latency monitoring
function monitorLatency() {
    const timeDiff = Math.abs(videoTime - audioTime)
    if (timeDiff > 0.05) {
        console.log(`Latency warning: ${(timeDiff * 1000).toFixed(1)}ms`)
    }
}
```

### Backend Optimizations (app.py)

#### Video Format Optimizations
```python
'format': {
    'bitrate': 1000000,
    'frameRate': 30,
    'keyframeInterval': 30,
    'latencyMode': 'ultraLowLatency'
}
```

## Testing and Monitoring

### 1. Browser Console Monitoring
Check the browser console for these log messages:
- `WebRTC connection state: connected`
- `Video started playing`
- `Latency warning: X.Xms`
- `Auto-syncing audio-video timing`

### 2. Latency Test Script
Use the provided `latency_test.py` script to measure:
- Speech request latency
- Continuous latency monitoring
- Performance trends over time

### 3. Manual Testing Steps
1. Open browser developer tools (F12)
2. Go to Console tab
3. Start avatar session
4. Speak some text
5. Monitor console for latency warnings
6. Check Network tab for WebRTC connection timing

## Troubleshooting Steps

### Step 1: Check WebRTC Connection
```javascript
// In browser console, check:
peerConnection.connectionState
peerConnection.iceConnectionState
```

### Step 2: Monitor Video Timing
```javascript
// Check video element properties:
const video = document.querySelector('video')
console.log('Video time:', video.currentTime)
console.log('Video buffered:', video.buffered)
```

### Step 3: Check Audio-Video Sync
```javascript
// Manual sync check:
const video = document.querySelector('video')
const audio = document.querySelector('audio')
console.log('Time diff:', Math.abs(video.currentTime - audio.currentTime))
```

### Step 4: Network Diagnostics
- Check network latency to Azure services
- Verify WebRTC connection quality
- Monitor ICE connection state

## Performance Tuning

### 1. Reduce Video Quality (if needed)
```python
'format': {
    'bitrate': 500000,  # Reduce from 1000000
    'frameRate': 24,    # Reduce from 30
}
```

### 2. Optimize Browser Settings
- Enable hardware acceleration
- Disable unnecessary browser extensions
- Use a modern browser (Chrome, Firefox, Edge)

### 3. Network Optimization
- Use wired connection instead of WiFi
- Close bandwidth-intensive applications
- Check firewall settings

## Expected Results

After implementing these optimizations:
- **Target latency**: < 100ms between speech and video
- **Acceptable latency**: 100-200ms
- **High latency warning**: > 200ms

## Additional Debugging

### Enable Verbose Logging
Add to your environment variables:
```bash
export AZURE_SPEECH_SDK_LOG_LEVEL=DEBUG
export AZURE_SPEECH_SDK_LOG_FILTER=ALL
```

### Monitor Azure Service Metrics
- Check Azure Speech Service health
- Monitor regional latency
- Verify service quotas and limits

## Support Resources

- [Azure Speech Service Documentation](https://docs.microsoft.com/en-us/azure/cognitive-services/speech-service/)
- [WebRTC Best Practices](https://webrtc.github.io/webrtc/)
- [Browser Media API Documentation](https://developer.mozilla.org/en-US/docs/Web/API/Media_APIs)

## Contact

For persistent issues:
1. Check Azure service status
2. Review application logs
3. Test with different browsers/devices
4. Contact Azure support with detailed logs
