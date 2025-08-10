# 🎓 Chandigarh University FAQ Backend

A dynamic FAQ generator backend for Chandigarh University that combines web scraping, AI-powered question answering, and a REST API to provide comprehensive FAQ management.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3+-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🌟 Features

- **🤖 AI-Powered Answers**: Uses OpenAI GPT to generate intelligent responses
- **🔍 Smart Search**: Fuzzy matching for typos and similar questions  
- **🕷️ Web Scraping**: Automatically collects data from official CU website
- **📡 REST API**: Complete API for frontend integration
- **🗄️ Dynamic Database**: JSON-based storage with automatic updates
- **🛡️ Security**: Input sanitization and CORS support
- **📱 Frontend Ready**: Includes example chatbot and integration guides

## API Endpoints

### Main Endpoints
- `GET /faq?query=<question>` - Get answer for a question
- `POST /faq` - Add new FAQ manually
- `GET /categories` - Get all available categories
- `GET /categories/<category>/faqs` - Get FAQs by category

### Admin Endpoints
- `POST /admin/scrape` - Trigger web scraping (requires auth)
- `GET /admin/stats` - Get database statistics
- `GET /health` - Health check

## Installation

1. **Clone and setup**:
   ```bash
   git clone <repository>
   cd cu-faq-backend
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment setup**:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Required Environment Variables**:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   FLASK_ENV=development
   FLASK_DEBUG=True
   DATABASE_PATH=faq_database.json
   PORT=5000
   ADMIN_KEY=your_admin_key_here
   ```

## Usage

### Start the Server
```bash
python app.py
```

The server will start on `http://localhost:5000`

### Example API Calls

**Get FAQ Answer**:
```bash
curl "http://localhost:5000/faq?query=What is the admission process?"
```

**Add New FAQ**:
```bash
curl -X POST http://localhost:5000/faq \
  -H "Content-Type: application/json" \
  -d '{
    "category": "Admissions",
    "question": "What documents are required for admission?",
    "answer": "You need 10th/12th marksheets, transfer certificate, and passport photos.",
    "source": "Official Website"
  }'
```

**Get Categories**:
```bash
curl http://localhost:5000/categories
```

### Response Format

All responses follow this JSON structure:
```json
{
  "status": "success",
  "query": "user question",
  "answer": "generated answer",
  "related_questions": [
    {
      "question": "related question",
      "category": "category name"
    }
  ],
  "source": "source of information",
  "timestamp": "2025-01-09T12:00:00"
}
```

## Architecture

### Components

1. **Database Manager** (`database.py`)
   - JSON-based storage
   - Fuzzy search capabilities
   - CRUD operations for FAQs

2. **Web Scraper** (`scraper.py`)
   - Scrapes Chandigarh University website
   - Automatic categorization
   - Duplicate detection and removal

3. **AI Service** (`ai_service.py`)
   - OpenAI integration
   - Context-aware answer generation
   - Question categorization

4. **Flask API** (`app.py`)
   - RESTful endpoints
   - Input sanitization
   - Error handling

### Data Flow

1. User sends query to `/faq` endpoint
2. System searches existing FAQ database
3. If found: return existing answer
4. If not found: generate answer using AI
5. Store new Q&A pair in database
6. Return answer with related questions

### Categories

FAQs are organized into these categories:
- Admissions
- Courses
- Fees
- Hostel
- Events
- Placements
- Campus Life
- Academic
- Library
- Transportation
- General

## Security Features

- Input sanitization to prevent XSS attacks
- Request size limits
- Admin endpoint authentication
- CORS support for frontend integration
- Safe HTML content handling

## Database Schema

Each FAQ entry contains:
```json
{
  "id": 1,
  "category": "Admissions",
  "question": "What is the admission process?",
  "answer": "Detailed answer here...",
  "source": "https://www.cuchd.in/admissions",
  "last_updated": "2025-01-09T12:00:00"
}
```

## Deployment

### Local Development
```bash
python app.py
```

### Production with Gunicorn
```bash
gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
```

## Monitoring

- Health check endpoint: `/health`
- Statistics endpoint: `/admin/stats`
- Comprehensive logging for debugging
- Error handling with proper HTTP status codes

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions:
- Create an issue on GitHub
- Contact: support@cufaqbot.com
- Documentation: See API endpoints above

## Changelog

### v1.0.0
- Initial release
- Basic FAQ search and AI generation
- Web scraping functionality
- REST API implementation
- Admin endpoints and statistics
