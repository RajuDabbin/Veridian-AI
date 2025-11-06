# Veridian - AI Plant Detection & Therapeutic Analysis

A comprehensive plant identification system that uses deep learning to identify plant species and predict therapeutic compounds and their bioactivities.

## Project Structure

```
├── veridian/                          # Main Django backend
│   ├── biochem_api/                   # Django project settings
│   ├── predictor/                     # Core ML prediction app
│   │   ├── data/                      # Training data and bioactivities
│   │   ├── dataset/                   # Processed image datasets
│   │   ├── original_dataset/          # Raw plant images by species
│   │   └── templates/                 # HTML templates
│   └── veridian-ai-plant-detection/   # Next.js frontend
├── requirements.txt                   # Python dependencies
└── .gitignore                        # Git ignore rules
```

## Features

- **Plant Species Identification**: CNN-based image classification for 14 plant species
- **Compound Analysis**: Lookup phytochemicals for identified plants
- **Therapeutic Prediction**: ML-based prediction of therapeutic uses
- **Web Interface**: Modern Next.js frontend with chatbot integration
- **REST API**: Django backend with CORS support

## Supported Plant Species

Amaranth, Basale, Curry, Drumstick, Guava, Jasmine, Karanda, Lemon, Mint, Neem, Oleander, Peepal, Pomegranate, Tulsi

## Setup Instructions

### Backend (Django)

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment variables:**
   ```bash
   cp veridian/.env.example veridian/.env
   # Edit .env and add your Gemini API key
   ```

3. **Run Django server:**
   ```bash
   cd veridian
   python manage.py migrate
   python manage.py runserver
   ```

### Frontend (Next.js)

1. **Install Node.js dependencies:**
   ```bash
   cd veridian/veridian-ai-plant-detection
   npm install
   ```

2. **Set up environment variables:**
   ```bash
   cp .env.example .env.local
   # Edit .env.local and add your Gemini API key
   ```

3. **Run development server:**
   ```bash
   npm run dev
   ```

## API Endpoints

- `POST /predict/` - Upload plant image for identification and analysis
- `GET /chatbot/` - Access chatbot interface

## Environment Variables

- `GEMINI_API_KEY` - Google Gemini API key for AI features
- `NEXT_PUBLIC_GEMINI_API_KEY` - Gemini API key for frontend

## Technologies Used

- **Backend**: Django, TensorFlow, NumPy, Pillow
- **Frontend**: Next.js, React, TypeScript, Tailwind CSS
- **AI/ML**: TensorFlow/Keras, Google Generative AI
- **Database**: SQLite (development)

## Model Information

- **Plant Classifier**: CNN trained on 14 plant species
- **Input Size**: 128x128 RGB images
- **Architecture**: Custom CNN with data augmentation
- **Therapeutic Predictor**: Rule-based compound lookup system

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is part of a final year academic project.