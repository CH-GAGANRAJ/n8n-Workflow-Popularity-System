from flask import Flask, jsonify, request
from data_manager import DataManager
from config import API_HOST, API_PORT

app = Flask(__name__)
data_manager = DataManager()


@app.route('/', methods=['GET'])
def home():
    """API home endpoint with usage information"""
    return jsonify({
        'message': 'n8n Workflow Popularity System API',
        'version': '1.0.0',
        'endpoints': {
            '/workflows': 'Get all workflows (supports ?platform=, ?country=, ?limit= parameters)',
            '/workflows/top': 'Get top workflows (supports ?limit= parameter)',
            '/workflows/platform/<platform>': 'Get workflows by platform (youtube, forum, google)',
            '/workflows/country/<country>': 'Get workflows by country (US, IN)',
            '/stats': 'Get summary statistics',
            '/update': 'Trigger data update (POST)'
        }
    })


@app.route('/workflows', methods=['GET'])
def get_workflows():
    """Get workflows with optional filtering"""
    platform = request.args.get('platform')
    country = request.args.get('country')
    limit = request.args.get('limit', type=int)

    # Load data
    data = data_manager.load_data()
    if not data:
        return jsonify({'error': 'No data available. Please trigger an update first.'}), 404

    workflows = data['workflows']

    # Apply filters
    if platform:
        workflows = [w for w in workflows if w['platform'].lower() == platform.lower()]

    if country:
        workflows = [w for w in workflows if w['country'].upper() == country.upper()]

    if limit:
        workflows = workflows[:limit]

    return jsonify({
        'workflows': workflows,
        'count': len(workflows),
        'last_updated': data.get('last_updated')
    })


@app.route('/workflows/top', methods=['GET'])
def get_top_workflows():
    """Get top workflows across all platforms"""
    limit = request.args.get('limit', default=50, type=int)

    workflows = data_manager.get_top_workflows(limit)

    if not workflows:
        return jsonify({'error': 'No data available. Please trigger an update first.'}), 404

    return jsonify({
        'workflows': workflows,
        'count': len(workflows)
    })


@app.route('/workflows/platform/<platform>', methods=['GET'])
def get_workflows_by_platform(platform):
    """Get workflows by platform"""
    limit = request.args.get('limit', type=int)

    workflows = data_manager.get_workflows_by_platform(platform)

    if limit:
        workflows = workflows[:limit]

    return jsonify({
        'platform': platform,
        'workflows': workflows,
        'count': len(workflows)
    })


@app.route('/workflows/country/<country>', methods=['GET'])
def get_workflows_by_country(country):
    """Get workflows by country"""
    limit = request.args.get('limit', type=int)

    workflows = data_manager.get_workflows_by_country(country)

    if limit:
        workflows = workflows[:limit]

    return jsonify({
        'country': country.upper(),
        'workflows': workflows,
        'count': len(workflows)
    })


@app.route('/stats', methods=['GET'])
def get_stats():
    """Get summary statistics"""
    stats = data_manager.get_stats()
    return jsonify(stats)


@app.route('/update', methods=['POST'])
def update_data():
    """Trigger data update"""
    try:
        workflows = data_manager.update_data()
        return jsonify({
            'message': 'Data updated successfully',
            'workflows_collected': len(workflows),
            'timestamp': data_manager.load_data().get('last_updated')
        })
    except Exception as e:
        return jsonify({'error': f'Update failed: {str(e)}'}), 500


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'n8n-workflow-popularity-api'
    })


@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Initialize data if not exists
    dm = get_data_manager()
    data = dm.load_data()
    if not data:
        print("No existing data found. Fetching initial data...")
        try:
            dm.update_data()
            print("Initial data collection completed.")
        except Exception as e:
            print(f"Warning: Initial data collection failed: {e}")
            print("API will start but data endpoints may return empty results.")

    print(f"Starting API server on {API_HOST}:{API_PORT}")
    app.run(host=API_HOST, port=API_PORT, debug=True)