# 🚀 Viral Shorts Analyzer

An intelligent analytics platform to understand what makes short-form video content go viral. Analyze trends, predict virality potential, and optimize content strategy using data-driven insights.

## ✨ Features

### 📊 Core Analytics
- **Trend Detection** - Identify trending topics, music, hashtags in viral shorts
- **Engagement Metrics** - Track views, likes, comments, shares, watch time
- **Content Pattern Analysis** - Analyze video length, editing styles, caption patterns
- **Creator Benchmarking** - Compare performance across creators
- **Viral Score Prediction** - ML-powered virality prediction engine

### 🎯 Advanced Features
- **Real-time Monitoring** - Track trending content as it emerges
- **Competitor Analysis** - Analyze competitor channels and strategies
- **Music & Sound Trends** - Identify trending audio elements
- **Hashtag Intelligence** - Track hashtag performance and reach
- **Upload Strategy** - Analyze optimal upload times and frequencies
- **Interactive Dashboard** - Visualize insights and metrics

## 🛠️ Tech Stack

| Layer | Technologies |
|-------|---------------|
| **Backend** | Python 3.9+, FastAPI, Uvicorn |
| **Database** | PostgreSQL, SQLAlchemy ORM |
| **Frontend** | React 18, Next.js 13, Tailwind CSS |
| **ML/Analytics** | TensorFlow, Scikit-learn, Pandas, NumPy |
| **APIs** | YouTube Data API v3 |
| **Caching** | Redis |
| **Deployment** | Docker, Docker Compose |

## 📋 Prerequisites

- Python 3.9+
- Node.js 16+
- PostgreSQL 12+
- YouTube Data API Key ([Get one here](https://developers.google.com/youtube/registering_an_application))
- Redis (optional, for caching)

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/charactercrafters5-blip/viral-shorts-analyzer.git
cd viral-shorts-analyzer
```

### 2. Backend Setup
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Update .env with your YouTube API key and database credentials

# Run migrations
alembic upgrade head

# Start backend server
uvicorn app.main:app --reload
```

### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Backend: `http://localhost:8000`
Frontend: `http://localhost:3000`

## 📁 Project Structure

```
viral-shorts-analyzer/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── schemas/
│   │   └── utils/
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── pages/
│   ├── components/
│   ├── styles/
│   └── package.json
├── docker-compose.yml
└── README.md
```

## 🔌 API Endpoints

### Videos
- `GET /api/videos` - List analyzed videos
- `POST /api/videos/analyze` - Analyze a new video
- `GET /api/videos/{video_id}` - Get video details

### Trends
- `GET /api/trends/trending` - Get trending topics
- `GET /api/trends/hashtags` - Trending hashtags
- `GET /api/trends/music` - Trending music/sounds

### Analytics
- `POST /api/analytics/predict-virality` - Predict virality score
- `GET /api/analytics/content-patterns` - Content pattern analysis

## 🤖 ML Models

Virality Prediction based on:
- Video metadata (length, title length)
- Initial engagement rate
- Hashtag strength
- Trending topics correlation
- Upload timing
- Creator's historical performance

## 🔒 Privacy & Legal

- ✅ Uses official YouTube Data API v3 (legal)
- ✅ Respects YouTube Terms of Service
- ✅ No content is downloaded or stored
- ✅ Only aggregates publicly available data

## 📝 License

MIT License - see LICENSE file for details

## 📧 Support

For issues or suggestions, please [open an issue](https://github.com/charactercrafters5-blip/viral-shorts-analyzer/issues).

---

**Happy analyzing! 🎥📊**