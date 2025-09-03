"""Routes for server"""

import threading
import logging
from logging.handlers import RotatingFileHandler
import time
from flask import request, jsonify  # type: ignore
from app import webserver

shutdown_flag = threading.Event()
logging.basicConfig(
    handlers=[RotatingFileHandler(
        './webserver.log', maxBytes=100000, backupCount=10)],
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s [%(name)s.%(funcName)s:%(lineno)d] %(message)s",
    datefmt='%Y-%m-%dT%H:%M:%S')
logging.Formatter.converter = time.gmtime
logger = logging.getLogger(__name__)

@webserver.route('/api/get_results/<job_id>', methods=['GET'])
def get_response(job_id):
    """get info about a job"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    # Check if job_id is valid
    if int(job_id) < 1 or int(job_id) > len(webserver.tasks_runner.jobs_status):
        logger.error('Invalid job_id for get_response by job_id')
        return jsonify({'status': 'error', 'reason': 'Invalid job_id'})

    # Check if job_id is done and return the result
    res = webserver.tasks_runner.jobs_status[int(job_id) - 1]
    if res[f'job_id_{job_id}'] == 'done':
        logger.info('Job is done, showing info to user')
        return jsonify({'status': 'done', 'data': res['data']})

    # If not, return running status
    logger.info('Job still running')
    return jsonify({'status': 'running'})

@webserver.route('/api/states_mean', methods=['POST'])
def states_mean_request():
    """make request for states_mean"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    # Get request data
    data = request.json
    valid_questions = webserver.data_ingestor.valid_questions

    if 'question' not in data:
        logger.error('No question provided in states_mean_request')
        return jsonify({"status": "Bad request, send question"})

    if data['question'] not in valid_questions:
        logger.error(
            'Question provided in states_mean_request but not known by server')
        return jsonify({"status": "Bad request, send a valid question"})

    # Register job. Don't wait for task to finish
    # Increment job_id counter
    # Return associated job_id

    task = webserver.data_ingestor.states_mean
    job_id = webserver.job_counter
    webserver.tasks_runner.submit(task, job_id, [data['question']])
    webserver.job_counter = webserver.job_counter + 1

    logger.info('states_mean_request created added task in threadpool with job_id %i', job_id)
    return jsonify({"status": "done", 'job_id': job_id})

@webserver.route('/api/state_mean', methods=['POST'])
def state_mean_request():
    """make request for state_mean"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    data = request.json
    valid_questions = webserver.data_ingestor.valid_questions

    if 'question' not in data:
        logger.error('No question provided in state_mean_request')
        return jsonify({"status": "Bad request, send question"})

    if data['question'] not in valid_questions:
        logger.error(
            'Question provided in state_mean_request but not known by server')
        return jsonify({"status": "Bad request, send a valid question"})

    # Get request data
    # Register job. Don't wait for task to finish
    # Increment job_id counter
    # Return associated job_id

    task = webserver.data_ingestor.state_mean
    job_id = webserver.job_counter
    args = [data['question'], data['state']]
    webserver.tasks_runner.submit(task, job_id, args)
    webserver.job_counter = webserver.job_counter + 1

    logger.info(
        'state_mean_request created added task in threadpool with job_id %i', job_id)
    return jsonify({"status": "done", 'job_id': job_id})


@webserver.route('/api/best5', methods=['POST'])
def best5_request():
    """make request for best5"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    data = request.json
    valid_questions = webserver.data_ingestor.valid_questions

    if 'question' not in data:
        logger.error('No question provided in best5_request')
        return jsonify({"status": "Bad request, send question"})

    if data['question'] not in valid_questions:
        logger.error(
            'Question provided in best5_request but not known by server')
        return jsonify({"status": "Bad request, send a valid question"})

    # Get request data
    # Register job. Don't wait for task to finish
    # Increment job_id counter
    # Return associated job_id

    task = webserver.data_ingestor.best5
    job_id = webserver.job_counter
    args = [data['question']]
    webserver.tasks_runner.submit(task, job_id, args)
    webserver.job_counter = webserver.job_counter + 1

    logger.info(
        'best5_request created added task in threadpool with job_id %i', job_id)
    return jsonify({"status": "done", 'job_id': job_id})

@webserver.route('/api/worst5', methods=['POST'])
def worst5_request():
    """make request for worst5"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    data = request.json
    valid_questions = webserver.data_ingestor.valid_questions

    if 'question' not in data:
        logger.error('No question provided in worst5_request')
        return jsonify({"status": "Bad request, send question"})

    if data['question'] not in valid_questions:
        logger.error(
            'Question provided in worst5_request but not known by server')
        return jsonify({"status": "Bad request, send a valid question"})

    # Get request data
    # Register job. Don't wait for task to finish
    # Increment job_id counter
    # Return associated job_id

    task = webserver.data_ingestor.worst5
    job_id = webserver.job_counter
    args = [data['question']]
    webserver.tasks_runner.submit(task, job_id, args)
    webserver.job_counter = webserver.job_counter + 1

    logger.info(
        'worst5_request created added task in threadpool with job_id %i', job_id)
    return jsonify({"status": "done", 'job_id': job_id})

@webserver.route('/api/global_mean', methods=['POST'])
def global_mean_request():
    """make request for global_mean"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    data = request.json
    valid_questions = webserver.data_ingestor.valid_questions

    if 'question' not in data:
        logger.error('No question provided in request')
        return jsonify({"status": "Bad request, send global_mean_request"})

    if data['question'] not in valid_questions:
        logger.error(
            'Question provided in global_mean_request but not known by server')
        return jsonify({"status": "Bad request, send a valid question"})

    # Get request data
    # Register job. Don't wait for task to finish
    # Increment job_id counter
    # Return associated job_id

    task = webserver.data_ingestor.global_mean
    job_id = webserver.job_counter
    args = [data['question']]
    webserver.tasks_runner.submit(task, job_id, args)
    webserver.job_counter = webserver.job_counter + 1

    logger.info(
        'global_mean_request created added task in threadpool with job_id %i', job_id)
    return jsonify({"status": "done", 'job_id': job_id})

@webserver.route('/api/diff_from_mean', methods=['POST'])
def diff_from_mean_request():
    """make request for difference_from_global_mean"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    data = request.json
    valid_questions = webserver.data_ingestor.valid_questions

    if 'question' not in data:
        logger.error('No question provided in diff_from_mean_request')
        return jsonify({"status": "Bad request, send question"})

    if data['question'] not in valid_questions:
        logger.error(
            'Question provided in diff_from_mean_request but not known by server')
        return jsonify({"status": "Bad request, send a valid question"})

    # Get request data
    # Register job. Don't wait for task to finish
    # Increment job_id counter
    # Return associated job_id

    task = webserver.data_ingestor.diff_from_mean
    job_id = webserver.job_counter
    args = [data['question']]
    webserver.tasks_runner.submit(task, job_id, args)
    webserver.job_counter = webserver.job_counter + 1

    logger.info(
        'diff_from_mean_request created added task in threadpool with job_id %i', job_id)
    return jsonify({"status": "done", 'job_id': job_id})

@webserver.route('/api/state_diff_from_mean', methods=['POST'])
def state_diff_from_mean_request():
    """make request for state_difference_from_global_mean"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    data = request.json
    valid_questions = webserver.data_ingestor.valid_questions

    if 'question' not in data:
        logger.error('No question provided in state_diff_from_mean_request')
        return jsonify({"status": "Bad request, send question"})

    if data['question'] not in valid_questions:
        logger.error(
            'Question provided in state_diff_from_mean_request but not known by server')
        return jsonify({"status": "Bad request, send a valid question"})

    # Get request data
    # Register job. Don't wait for task to finish
    # Increment job_id counter
    # Return associated job_id

    task = webserver.data_ingestor.state_diff_from_mean
    job_id = webserver.job_counter
    args = [data['question'], data['state']]
    webserver.tasks_runner.submit(task, job_id, args)
    webserver.job_counter = webserver.job_counter + 1

    logger.info(
        'state_diff_from_mean_request created added task in threadpool with job_id %i', job_id)
    return jsonify({"status": "done", 'job_id': job_id})

@webserver.route('/api/mean_by_category', methods=['POST'])
def mean_by_category_request():
    """make request for mean_by_category"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    data = request.json
    valid_questions = webserver.data_ingestor.valid_questions

    if 'question' not in data:
        logger.error('No question provided in mean_by_category_request')
        return jsonify({"status": "Bad request, send question"})

    if data['question'] not in valid_questions:
        logger.error(
            'Question provided in mean_by_category_request but not known by server')
        return jsonify({"status": "Bad request, send a valid question"})

    # Get request data
    # Register job. Don't wait for task to finish
    # Increment job_id counter
    # Return associated job_id

    task = webserver.data_ingestor.mean_by_category
    job_id = webserver.job_counter
    args = [data['question']]
    webserver.tasks_runner.submit(task, job_id, args)
    webserver.job_counter = webserver.job_counter + 1

    logger.info(
        'mean_by_category_request created added task in threadpool with job_id %i', job_id)
    return jsonify({"status": "done", 'job_id': job_id})

@webserver.route('/api/state_mean_by_category', methods=['POST'])
def state_mean_by_category_request():
    """make request for state_mean_by_category"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    data = request.json
    valid_questions = webserver.data_ingestor.valid_questions

    if 'question' not in data:
        logger.error('No question provided in state_mean_by_category_request')
        return jsonify({"status": "Bad request, send question"})

    if data['question'] not in valid_questions:
        logger.error(
            'Question provided in state_mean_by_category_request but not known by server')
        return jsonify({"status": "Bad request, send a valid question"})

    # Get request data
    # Register job. Don't wait for task to finish
    # Increment job_id counter
    # Return associated job_id

    task = webserver.data_ingestor.state_mean_by_category
    job_id = webserver.job_counter
    args = [data['question'], data['state']]
    webserver.tasks_runner.submit(task, job_id, args)
    webserver.job_counter = webserver.job_counter + 1

    logger.info(
        'state_mean_by_category_request created added task in threadpool with job_id %i', job_id)
    return jsonify({"status": "done", 'job_id': job_id})

@webserver.route('/api/graceful_shutdown', methods=['GET'])
def graceful_shutdown_request():
    """make request for terminating processes of sever"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    webserver.tasks_runner.close()
    shutdown_flag.set()

    logger.info('Server is shutting down after request done successfully')
    return jsonify("Server is shutting down")

@webserver.route('/api/jobs', methods=['GET'])
def jobs_request():
    """make request to get info about all jobs"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    logger.info('jobs_request done successfully')
    return jsonify({"status": "done", 'data': webserver.tasks_runner.jobs_status})

@webserver.route('/api/num_jobs', methods=['GET'])
def num_jobs_request():
    """make request to see current jobs working"""
    # Check if server is still running
    if shutdown_flag.is_set():
        logger.error('Tried to make num_jobs_request with server closed')
        return jsonify(message="Server is in shutdown mode"), 503

    logger.info('num_jobs_request done successfully')
    return jsonify({"status": "done", 'data': webserver.tasks_runner.jobs})

# You can check localhost in your browser to see what this displays
@webserver.route('/')
@webserver.route('/index')
def index():
    """prepare root of server"""

    routes = get_defined_routes()
    msg = "Hello, World!\n Interact with the webserver using one of the defined routes:\n"

    # Display each route as a separate HTML <p> tag
    paragraphs = ""
    for route in routes:
        paragraphs += f"<p>{route}</p>"

    msg += paragraphs
    return msg

def get_defined_routes():
    """get all routes"""
    routes = []
    for rule in webserver.url_map.iter_rules():
        methods = ', '.join(rule.methods)
        routes.append(f"Endpoint: \"{rule}\" Methods: \"{methods}\"")
    return routes
