"""
Application Routes
Defines all URL endpoints and their handlers.
"""
from flask import Blueprint, render_template, jsonify
from app.data import PORTFOLIO_DATA

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    """Render the main portfolio page."""
    return render_template(
        'index.html',
        projects=PORTFOLIO_DATA['projects'],
        skills=PORTFOLIO_DATA['skills'],
        experiences=PORTFOLIO_DATA['experiences'],
        certifications=PORTFOLIO_DATA['certifications']
    )


@bp.route('/api/projects')
def get_projects():
    """Return JSON list of all projects."""
    return jsonify(PORTFOLIO_DATA['projects'])


@bp.route('/api/skills')
def get_skills():
    """Return JSON object of all skills."""
    return jsonify(PORTFOLIO_DATA['skills'])


@bp.route('/api/experience')
def get_experience():
    """Return JSON list of work experience."""
    return jsonify(PORTFOLIO_DATA['experiences'])


@bp.route('/api/certifications')
def get_certifications():
    """Return JSON list of certifications."""
    return jsonify(PORTFOLIO_DATA['certifications'])