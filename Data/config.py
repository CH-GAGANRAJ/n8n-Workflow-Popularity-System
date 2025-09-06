import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY')
API_HOST = os.getenv('API_HOST', '0.0.0.0')
API_PORT = int(os.getenv('API_PORT', 5000))
UPDATE_FREQUENCY = int(os.getenv('UPDATE_FREQUENCY', 24))

# Search terms for n8n workflows
N8N_SEARCH_TERMS = [
    'n8n automation workflow',
    'n8n slack integration',
    'n8n google sheets automation',
    'n8n webhook tutorial',
    'n8n email automation',
    'n8n database workflow',
    'n8n api integration',
    'n8n crm automation',
    'n8n social media automation',
    'n8n file processing',
    'n8n notification workflow',
    'n8n data sync',
    'n8n task automation',
    'n8n workflow tutorial',
    'n8n integration examples'
]

# Trends Configuration
USE_SYNTHETIC_TRENDS = os.getenv('USE_SYNTHETIC_TRENDS', 'false').lower() == 'true'

# Countries to analyze
COUNTRIES = ['US', 'IN']

# Forum URL
N8N_FORUM_URL = "https://community.n8n.io"