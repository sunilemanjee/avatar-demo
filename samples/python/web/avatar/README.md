# Azure TTS Talking Avatar Chat Application

A real-time chat application with Azure AI services integration featuring:
- **Speech-to-Text** (STT) for voice input
- **Azure OpenAI** for intelligent responses  
- **Text-to-Speech Avatar** (TTS) for animated responses
- **Real-time latency monitoring** for performance optimization

## Features

- 🎤 Voice input with speech recognition
- 🤖 AI-powered chat responses via Azure OpenAI
- 👤 Animated avatar with synchronized speech
- 📊 Real-time latency metrics (AOAI, TTS, STT)
- 🔄 WebSocket support for low-latency communication
- 🎨 Customizable avatar characters and styles

## Quick Start

### Prerequisites
- Python 3.7 or later
- Azure AI Services resources:
  - **Speech Service** (with TTS Avatar support)
  - **Azure OpenAI Service** 
  - **Cognitive Search** (optional, for "on your data" scenarios)

### Setup

1. **Clone and setup environment:**
```bash
# Create virtual environment
python3 -m venv avatar-env

# Activate virtual environment
# On macOS/Linux:
source avatar-env/bin/activate
# On Windows:
avatar-env\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

2. **Configure environment variables:**
Create a `variables.env` file with your Azure credentials:
```bash
# Speech Service
SPEECH_REGION=eastus2
SPEECH_KEY=your_speech_key_here
SPEECH_RESOURCE_URL=/subscriptions/your_subscription/resourceGroups/your_rg/providers/Microsoft.CognitiveServices/accounts/your_account

# Azure OpenAI
AZURE_OPENAI_ENDPOINT=https://your-openai.openai.azure.com/
AZURE_OPENAI_API_KEY=your_openai_key_here
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o
```

3. **Run the application:**
```bash
python -m flask run -h 0.0.0.0 -p 5000
```

4. **Access the application:**
- Basic avatar demo: `http://localhost:5000/basic`
- Chat application: `http://localhost:5000/chat`

### Available Regions
TTS Avatar is available in: Southeast Asia, North Europe, West Europe, Sweden Central, South Central US, East US 2, and West US 2.

## Usage

### Basic Avatar Demo (`/basic`)
- Simple text-to-speech avatar demonstration
- Type text and watch the avatar speak it back
- Configure avatar appearance and voice settings

### Chat Application (`/chat`)
- Full conversational AI experience
- Voice input with speech recognition
- AI responses via Azure OpenAI
- Animated avatar responses with latency monitoring

## Configuration Options

### Avatar Settings
- **Character**: Choose from available avatar characters (default: `lisa`)
- **Style**: Select avatar style (default: `casual-sitting`)
- **Voice**: Configure TTS voice and language
- **Background**: Customize background color or image

### Chat Settings
- **System Prompt**: Set the AI's personality and context
- **Continuous Conversation**: Keep microphone active vs. push-to-talk
- **On Your Data**: Enable Azure Cognitive Search integration

## Latency Monitoring

The application provides real-time performance metrics:

- **AOAI Latency**: Time for Azure OpenAI to generate first sentence
- **TTS Latency**: Time from response received to avatar speaking
- **STT Latency**: Speech-to-text processing time
- **App Service Latency**: Application overhead

## Deployment

### Docker Deployment
```bash
# Build image
docker build -t avatar-chat .

# Run container
docker run -p 5000:5000 --env-file variables.env avatar-chat
```

### Azure Container Apps
1. Build and push Docker image to Azure Container Registry
2. Create Container App with environment variables
3. Deploy with WebSocket support enabled

## File Structure

```
├── app.py                 # Main Flask application
├── chat.html             # Chat interface
├── basic.html            # Basic demo interface
├── static/
│   ├── js/
│   │   ├── chat.js       # Chat functionality
│   │   └── basic.js      # Basic demo functionality
│   ├── css/
│   │   └── styles.css    # Styling
│   └── image/            # Static assets
├── requirements.txt      # Python dependencies
├── Dockerfile           # Container configuration
└── variables.env        # Environment variables (create this)
```

## Troubleshooting

- Ensure all Azure services are in supported regions
- Check microphone permissions in browser
- Verify environment variables are set correctly
- Monitor latency logs for performance issues
