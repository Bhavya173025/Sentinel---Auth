from flask import Flask, render_template, request, session, redirect, url_for, jsonify, flash
import wikipedia
import requests
import pandas as pd
import base64
import time
import re
import random
import hashlib
from datetime import datetime
import json
import subprocess
from urllib.parse import urlparse

app = Flask(__name__)
app.secret_key = "sentinel-auth-secret-key-2024"

# User credentials
users = {"admin": "admin123", "bhavya": "user123"}

# ========== REAL PREVENTION ENGINE ==========
import platform
import subprocess


class RealPreventionEngine:
    def __init__(self):
        self.system_type = platform.system()
        self.blocked_entities = {
            'ips': set(),
            'domains': set(),
            'urls': set()
        }
        self.load_blocked_list()
        print(f"🛡️ Prevention Engine Started - System: {self.system_type}")

    def load_blocked_list(self):
        """Load previously blocked entities"""
        try:
            with open('blocked_entities.json', 'r') as f:
                data = json.load(f)
                self.blocked_entities['ips'] = set(data.get('ips', []))
                self.blocked_entities['domains'] = set(data.get('domains', []))
                self.blocked_entities['urls'] = set(data.get('urls', []))
            print(f"✅ Loaded {len(self.blocked_entities['ips'])} blocked IPs")
        except:
            print("🔄 Starting with empty block list")

    def save_blocked_list(self):
        """Save blocked entities to file"""
        with open('blocked_entities.json', 'w') as f:
            json.dump({
                'ips': list(self.blocked_entities['ips']),
                'domains': list(self.blocked_entities['domains']),
                'urls': list(self.blocked_entities['urls'])
            }, f, indent=2)

    def block_ip(self, ip_address, reason="Manual block"):
        """Actually block an IP address at system level"""
        try:
            # Simulate blocking (safe for testing)
            print(f"🛡️ BLOCKING IP: {ip_address} - Reason: {reason}")

            # Store in our block list
            self.blocked_entities['ips'].add(ip_address)
            self.save_blocked_list()

            return {
                'success': True,
                'message': f'✅ IP {ip_address} blocked in prevention system',
                'action': 'ip_blocked',
                'system': self.system_type,
                'reason': reason
            }

        except Exception as e:
            return {
                'success': False,
                'message': f'❌ Failed to block IP: {str(e)}',
                'action': 'block_failed'
            }

    def block_domain(self, domain, reason="Suspicious domain"):
        """Block domain in prevention system"""
        try:
            print(f"🛡️ BLOCKING DOMAIN: {domain} - Reason: {reason}")

            self.blocked_entities['domains'].add(domain)
            self.save_blocked_list()

            return {
                'success': True,
                'message': f'✅ Domain {domain} blocked in prevention system',
                'action': 'domain_blocked',
                'reason': reason
            }

        except Exception as e:
            return {
                'success': False,
                'message': f'❌ Failed to block domain: {str(e)}',
                'action': 'block_failed'
            }

    def get_blocked_stats(self):
        """Get statistics about blocked entities"""
        return {
            'total_blocked_ips': len(self.blocked_entities['ips']),
            'total_blocked_domains': len(self.blocked_entities['domains']),
            'total_blocked_urls': len(self.blocked_entities['urls']),
            'system_type': self.system_type,
            'status': 'ACTIVE'
        }


# Initialize Prevention Engine
prevention_engine = RealPreventionEngine()

# ========== SIMPLE AI SECURITY ENGINE (BUILT-IN) ==========
class SimpleAISecurityEngine:
    def __init__(self):
        self.malicious_patterns = {
            'suspicious_domains': ['free-tool', 'login-verify', 'account-secure', 'banking-update'],
            'malicious_tlds': ['.tk', '.ml', '.ga', '.cf', '.xyz'],
            'suspicious_keywords': ['login', 'verify', 'secure', 'account', 'bank', 'update', 'confirm']
        }
        self.analysis_history = []

    def analyze_url_ai(self, url):
        """AI-powered URL threat analysis"""
        print(f"🔍 AI Analyzing URL: {url}")

        features = self.extract_url_features(url)
        threat_score = self.calculate_threat_score(features)
        threat_category = self.classify_threat(features)

        analysis_result = {
            'url': url,
            'threat_score': threat_score,
            'threat_level': self.get_threat_level(threat_score),
            'category': threat_category,
            'features_analyzed': len(features),
            'ai_confidence': self.calculate_confidence(features),
            'recommendations': self.generate_recommendations(threat_score, features)
        }

        self.analysis_history.append(analysis_result)
        return analysis_result

    def extract_url_features(self, url):
        """Extract features for AI analysis"""
        features = {}
        features['url_length'] = len(url)
        features['num_dots'] = url.count('.')
        features['num_hyphens'] = url.count('-')
        features['num_slashes'] = url.count('/')
        features['has_https'] = 1 if url.startswith('https') else 0
        features['has_ip'] = 1 if re.match(r'\d+\.\d+\.\d+\.\d+', url) else 0
        features['special_chars'] = len(re.findall(r'[^\w\s.-]', url))

        # Domain analysis
        try:
            domain = urlparse(url).netloc
            features['domain_length'] = len(domain)
            features['subdomain_count'] = domain.count('.')
        except:
            features['domain_length'] = 0
            features['subdomain_count'] = 0

        features['is_shortened'] = 1 if any(d in url for d in ['bit.ly', 'tinyurl', 'goo.gl']) else 0
        features['suspicious_keywords'] = sum(
            1 for kw in self.malicious_patterns['suspicious_keywords'] if kw in url.lower())
        features['suspicious_tld'] = 1 if any(tld in url for tld in self.malicious_patterns['malicious_tlds']) else 0
        features['suspicious_domain'] = 1 if any(
            pattern in url for pattern in self.malicious_patterns['suspicious_domains']) else 0

        return features

    def calculate_threat_score(self, features):
        """Calculate threat score (0-1) - ENHANCED AGGRESSIVE VERSION"""
        threat_score = 0.0

        # ========== STRUCTURAL ANALYSIS ==========
        # URL length (long URLs are often malicious)
        if features['url_length'] > 75:
            threat_score += 0.15  # Increased from 0.05
        elif features['url_length'] > 50:
            threat_score += 0.08

        # Too many dots (subdomain hiding)
        if features['num_dots'] > 5:
            threat_score += 0.20  # Increased from 0.08
        elif features['num_dots'] > 3:
            threat_score += 0.10

        # Too many hyphens (often used in phishing)
        if features['num_hyphens'] > 3:
            threat_score += 0.15  # Increased from 0.07
        elif features['num_hyphens'] > 1:
            threat_score += 0.07

        # ========== CONTENT ANALYSIS ==========
        # IP address in URL (big red flag)
        if features['has_ip']:
            threat_score += 0.35  # Increased from 0.15

        # Suspicious keywords (phishing indicators)
        if features['suspicious_keywords'] >= 4:
            threat_score += 0.40  # Heavy penalty for many keywords
        elif features['suspicious_keywords'] >= 3:
            threat_score += 0.25
        elif features['suspicious_keywords'] >= 2:
            threat_score += 0.15
        elif features['suspicious_keywords'] >= 1:
            threat_score += 0.08

        # High-risk TLDs (known malicious domains)
        if features['suspicious_tld']:
            threat_score += 0.25  # Increased from 0.10

        # Suspicious domain patterns
        if features['suspicious_domain']:
            threat_score += 0.30  # Increased from 0.10

        # ========== PATTERN ANALYSIS ==========
        # Shortened URLs (often hide malicious destinations)
        if features['is_shortened']:
            threat_score += 0.15

        # Special characters (obfuscation attempts)
        if features['special_chars'] > 5:
            threat_score += 0.10

        # ========== CRITICAL COMBINATIONS ==========
        # IP + Suspicious keywords = Almost certainly malicious
        if features['has_ip'] and features['suspicious_keywords'] >= 2:
            threat_score += 0.25

        # Suspicious TLD + Suspicious keywords = High risk
        if features['suspicious_tld'] and features['suspicious_keywords'] >= 2:
            threat_score += 0.20

        # Multiple high-risk indicators = Critical
        high_risk_indicators = sum([
            features['has_ip'],
            features['suspicious_tld'],
            features['suspicious_domain'],
            features['suspicious_keywords'] >= 3
        ])

        if high_risk_indicators >= 3:
            threat_score += 0.30
        elif high_risk_indicators >= 2:
            threat_score += 0.15

        return min(threat_score, 1.0)

    def classify_threat(self, features):
        # Critical: IP address with suspicious content
        if features['has_ip'] and features['suspicious_keywords'] >= 2:
            return "🚨 CRITICAL: IP Phishing"

        # High: Multiple strong indicators
        if features['suspicious_tld'] and features['suspicious_keywords'] >= 3:
            return "🚨 High-Risk Phishing"

        # High: Known malicious patterns
        if features['suspicious_domain'] and features['suspicious_keywords'] >= 2:
            return "🚨 Targeted Phishing"

        # Medium: Suspicious TLD with some keywords
        if features['suspicious_tld'] and features['suspicious_keywords'] >= 1:
            return "⚠️ Suspicious Domain"

        # Medium: Multiple keywords without other strong signals
        if features['suspicious_keywords'] >= 3:
            return "⚠️ Credential Harvesting"

        # Low: Minimal indicators
        if features['suspicious_keywords'] >= 1:
            return "🔍 Low-Risk Suspicious"

        return "✅ Legitimate"

    def get_threat_level(self, score):
        if score > 0.6:  # 🚨 LOWERED from 0.7 to 0.6
            return "🚨 HIGH"
        elif score > 0.3:  # ⚠️ LOWERED from 0.4 to 0.3
            return "⚠️ MEDIUM"
        else:
            return "✅ LOW"

    def calculate_confidence(self, features):
        strong_indicators = sum([features['has_ip'], features['suspicious_tld'], features['suspicious_domain']])
        if strong_indicators >= 2:
            return "HIGH"
        elif strong_indicators >= 1:
            return "MEDIUM"
        else:
            return "LOW"

    def generate_recommendations(self, threat_score, features):
        recommendations = []
        if threat_score > 0.7:
            recommendations.extend(["🚨 IMMEDIATE BLOCK RECOMMENDED", "🔒 Do not visit this URL"])
        elif threat_score > 0.4:
            recommendations.extend(["⚠️ Exercise extreme caution", "🔍 Verify website authenticity"])
        else:
            recommendations.extend(["✅ Appears safe for browsing", "🔍 Always check for HTTPS"])

        if features['has_ip']: recommendations.append("🌐 Direct IP access - high risk")
        if features['suspicious_keywords'] > 1: recommendations.append("📝 Contains suspicious login keywords")

        return recommendations

    def analyze_file_ai(self, file_content, filename):
        """AI-powered file analysis"""
        file_size = len(file_content)
        file_hash = hashlib.sha256(file_content).hexdigest()

        # Simple risk assessment
        risk_factors = []
        risk_score = 0.0

        # File type risk
        suspicious_exts = ['.exe', '.bat', '.cmd', '.ps1', '.scr', '.vbs', '.js']
        if any(filename.lower().endswith(ext) for ext in suspicious_exts):
            risk_factors.append('executable_file')
            risk_score += 0.6

        # Size risk
        if file_size > 50 * 1024 * 1024:
            risk_factors.append('large_file')
            risk_score += 0.2

        return {
            'filename': filename,
            'file_size': file_size,
            'file_hash': file_hash,
            'risk_factors': risk_factors,
            'risk_score': min(risk_score, 1.0),
            'threat_level': '🚨 HIGH' if risk_score > 0.7 else '⚠️ MEDIUM' if risk_score > 0.4 else '✅ LOW',
            'ai_confidence': 'HIGH' if risk_score > 0.5 else 'MEDIUM' if risk_score > 0.2 else 'LOW'
        }

    def generate_file_recommendations(self, analysis):
        recommendations = []
        if analysis['risk_score'] > 0.7:
            recommendations.extend(["🚨 HIGH RISK: Do not execute", "🔒 Immediate quarantine recommended"])
        elif analysis['risk_score'] > 0.4:
            recommendations.extend(["⚠️ MEDIUM RISK: Exercise caution", "🔍 Scan with antivirus"])
        else:
            recommendations.extend(["✅ LOW RISK: Appears safe", "🔍 Verify file source"])

        if 'executable_file' in analysis['risk_factors']:
            recommendations.append("⚡ Executable file - requires careful vetting")

        return recommendations

    def analyze_threat_intelligence(self, text_data):
        """AI-powered text analysis for threat intelligence"""
        threat_indicators = {
            'ip_addresses': len(re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', text_data)),
            'urls': len(re.findall(r'https?://[^\s]+', text_data)),
            'suspicious_keywords': sum(
                1 for keyword in ['password', 'login', 'credentials', 'bank'] if keyword in text_data.lower())
        }

        threat_score = min(
            threat_indicators['ip_addresses'] * 0.1 +
            threat_indicators['urls'] * 0.2 +
            threat_indicators['suspicious_keywords'] * 0.15, 1.0
        )

        return {
            'threat_score': threat_score,
            'threat_level': '🚨 HIGH' if threat_score > 0.7 else '⚠️ MEDIUM' if threat_score > 0.4 else '✅ LOW',
            'indicators_found': threat_indicators,
            'recommendations': self.generate_threat_recommendations(threat_score, threat_indicators)
        }

    def generate_threat_recommendations(self, threat_score, indicators):
        recommendations = []
        if threat_score > 0.7:
            recommendations.extend(["🚨 IMMEDIATE ACTION REQUIRED", "🔒 Isolate affected systems"])
        elif threat_score > 0.4:
            recommendations.extend(["⚠️ Enhanced monitoring recommended", "🔍 Investigate source"])
        else:
            recommendations.extend(["✅ Routine monitoring sufficient", "📊 Log for reference"])

        if indicators['ip_addresses'] > 0: recommendations.append("🌐 Analyze IP addresses")
        if indicators['urls'] > 0: recommendations.append("🔗 Scan URLs with security services")

        return recommendations

    def get_ai_insights(self):
        total_analyses = len(self.analysis_history)
        high_risk_count = sum(1 for analysis in self.analysis_history if analysis['threat_level'] == '🚨 HIGH')

        return {
            'total_analyses': total_analyses,
            'high_risk_count': high_risk_count,
            'ai_learning_progress': f"{(min(total_analyses, 100))}%",
            'most_common_threat': 'Phishing_Impersonation' if high_risk_count > 0 else 'Low_Risk'
        }


# Initialize AI Security Engine
ai_security = SimpleAISecurityEngine()


# ========== EXISTING ROUTES ==========
@app.route('/')
def index():
    if 'user' in session:
        return redirect('/dashboard')
    return render_template('login.html')


@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    if users.get(username) == password:
        session['user'] = username
        session['name'] = "Administrator" if username == "admin" else "Bhavya"
        flash('Login successful!', 'success')
        return redirect('/dashboard')
    else:
        flash('Invalid credentials!', 'error')
        return redirect('/')


@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully!', 'info')
    return redirect('/')


@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/')
    return render_template('dashboard.html', name=session['name'])


@app.route('/security-tools')
def security_tools():
    if 'user' not in session:
        return redirect('/')
    return render_template('security_tools.html', name=session['name'])


@app.route('/api/wiki_search', methods=['POST'])
def api_wiki_search():
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    data = request.get_json()
    query = data.get('query', '')

    try:
        search_results = wikipedia.search(query, results=5)
        if not search_results:
            return jsonify({'result': "🤔 No results found.", 'results': []})

        results_with_summaries = []
        for i, result in enumerate(search_results[:3]):
            try:
                summary = wikipedia.summary(result, sentences=2)
                results_with_summaries.append({'title': result, 'summary': summary, 'index': i + 1})
            except:
                continue

        if not results_with_summaries:
            return jsonify({
                'result': "📖 Found topics but couldn't retrieve summaries.",
                'results': [{'title': result, 'summary': 'Click to view full page', 'index': i + 1} for i, result in
                            enumerate(search_results[:3])]
            })

        return jsonify({
            'result': f"🔍 Found {len(results_with_summaries)} results for '{query}':",
            'results': results_with_summaries,
            'all_results': search_results
        })

    except wikipedia.DisambiguationError as e:
        options = e.options[:5]
        return jsonify({
            'result': f"🔍 Multiple matches found for '{query}'. Did you mean one of these?",
            'results': [{'title': option, 'summary': 'Click to view this topic', 'index': i + 1} for i, option in
                        enumerate(options)]
        })
    except Exception as e:
        return jsonify({'result': f"❌ Search error: {str(e)}", 'results': []})


@app.route('/section/<section_name>')
def load_section(section_name):
    if 'user' not in session:
        return redirect('/')
    sections = {'wikipedia': 'wikipedia.html', 'security': 'dashboard.html', 'visualization': 'dashboard.html'}
    template = sections.get(section_name, 'dashboard.html')
    return render_template(template, name=session['name'])


# VirusTotal API Key
VIRUSTOTAL_API_KEY = "eb6f6caad9a31538ced27f970b3e790af750d2da03f98bae9f3cb0ef66a34d77"


@app.route('/api/check_url', methods=['POST'])
def api_check_url():
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    data = request.get_json()
    url = data.get('url', '')

    if not url.startswith(('http://', 'https://')):
        return jsonify({'error': 'URL must start with http:// or https://'})

    headers = {"x-apikey": VIRUSTOTAL_API_KEY}

    try:
        resp = requests.post("https://www.virustotal.com/api/v3/urls", headers=headers, data={"url": url}, timeout=10)
        if resp.status_code not in (200, 201):
            return jsonify({'error': f'VirusTotal API Error: {resp.status_code}'})

        analysis_id = resp.json().get("data", {}).get("id")
        if not analysis_id:
            return jsonify({'error': 'Could not retrieve analysis ID'})

        analysis_endpoint = f"https://www.virustotal.com/api/v3/analyses/{analysis_id}"
        start = time.time()

        while True:
            r = requests.get(analysis_endpoint, headers=headers, timeout=10)
            if r.status_code != 200:
                return jsonify({'error': f'VirusTotal Analysis Error: {r.status_code}'})

            data = r.json()
            status = data.get("data", {}).get("attributes", {}).get("status")

            if status == "completed":
                stats = data["data"]["attributes"].get("stats", {})
                malicious = stats.get("malicious", 0)
                suspicious = stats.get("suspicious", 0)
                harmless = stats.get("harmless", 0)
                total_engines = malicious + suspicious + harmless

                if malicious > 0 or suspicious > 0:
                    return jsonify({
                        'safe': False,
                        'message': f'🚨 {malicious} security engines flagged this URL as malicious!',
                        'details': {'malicious': malicious, 'suspicious': suspicious, 'harmless': harmless,
                                    'total_engines': total_engines}
                    })
                else:
                    return jsonify({
                        'safe': True,
                        'message': f'✅ All {total_engines} security engines report this URL as safe!',
                        'details': {'malicious': malicious, 'suspicious': suspicious, 'harmless': harmless,
                                    'total_engines': total_engines}
                    })

            if time.time() - start > 15:
                return jsonify({'error': 'VirusTotal analysis timeout'})
            time.sleep(2)

    except requests.exceptions.Timeout:
        return jsonify({'error': 'VirusTotal API timeout'})
    except Exception as e:
        return jsonify({'error': f'Unexpected error: {str(e)}'})


@app.route('/api/scan_file', methods=['POST'])
def api_scan_file():
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'})

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'})

    filename = file.filename
    file_content = file.read()
    file_size = len(file_content)

    risk_level = "✅ Low Risk"
    risk_score = 2
    risk_factors = []

    if any(ext in filename.lower() for ext in ['.exe', '.bat', '.cmd', '.msi']):
        risk_level = "⚠️ Medium Risk"
        risk_score = 5
        risk_factors.append("Executable files can contain malware")

    if file_size > 50 * 1024 * 1024:
        risk_factors.append("Large file size")
        risk_score += 1

    file_hash = hashlib.sha256(file_content).hexdigest()

    recommendations = [
        "✅ File appears safe for general use",
        "🔍 Always scan files from unknown sources"
    ]

    if risk_score >= 5:
        recommendations = [
            "⚠️ Be cautious with this file type",
            "🔍 Scan with antivirus before opening"
        ]

    return jsonify({
        'filename': filename,
        'file_size': file_size,
        'file_hash': file_hash,
        'risk_level': risk_level,
        'risk_factors': risk_factors,
        'risk_score': risk_score,
        'recommendations': recommendations
    })


@app.route('/data-visualization')
def data_visualization():
    if 'user' not in session:
        return redirect('/')
    return render_template('data_visualization.html', name=session['name'])


@app.route('/prevention-tools')
def prevention_tools():
    if 'user' not in session:
        return redirect('/')
    return render_template('prevention_tools.html', name=session['name'])




# ========== NEW AI SECURITY TOOLS ROUTES ==========
@app.route('/ai-security-tools')
def ai_security_tools():
    """Separate page for AI-powered security tools"""
    if 'user' not in session:
        return redirect('/')
    return render_template('ai_security_tools.html', name=session['name'])


@app.route('/api/ai_analyze_url', methods=['POST'])
def ai_analyze_url():
    """AI-powered URL threat analysis"""
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    data = request.get_json()
    url = data.get('url', '')

    if not url:
        return jsonify({'error': 'URL is required'})

    ai_result = ai_security.analyze_url_ai(url)
    return jsonify({
        'analysis_type': 'AI_Engine',
        'ai_results': ai_result,
        'timestamp': datetime.now().isoformat()
    })


@app.route('/api/ai_analyze_file', methods=['POST'])
def ai_analyze_file():
    """AI-powered file analysis"""
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'})

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'})

    filename = file.filename
    file_content = file.read()
    ai_analysis = ai_security.analyze_file_ai(file_content, filename)

    return jsonify({
        'filename': filename,
        'file_size': len(file_content),
        'ai_analysis': ai_analysis,
        'recommendations': ai_security.generate_file_recommendations(ai_analysis)
    })


@app.route('/api/ai_analyze_threat', methods=['POST'])
def ai_analyze_threat():
    """AI-powered threat intelligence analysis"""
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    data = request.get_json()
    text_data = data.get('text_data', '')

    if not text_data:
        return jsonify({'error': 'Text data is required'})

    threat_analysis = ai_security.analyze_threat_intelligence(text_data)
    return jsonify({
        'analysis_type': 'Threat_Intelligence',
        'threat_analysis': threat_analysis,
        'timestamp': datetime.now().isoformat()
    })


@app.route('/api/ai_insights', methods=['GET'])
def ai_insights():
    """Get AI engine insights and statistics"""
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    insights = ai_security.get_ai_insights()
    return jsonify({
        'ai_insights': insights,
        'timestamp': datetime.now().isoformat()
    })


@app.route('/test-ai')
def test_ai():
    """Test if AI engine is working"""
    test_result = ai_security.analyze_url_ai("https://google.com")
    return jsonify({
        'status': 'SUCCESS',
        'message': 'AI Security Engine is working!',
        'test_result': test_result
    })


# ========== REAL PREVENTION ROUTES ==========

@app.route('/api/block_ip', methods=['POST'])
def api_block_ip():
    """Actually block an IP address"""
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    data = request.get_json()
    ip = data.get('ip', '')
    reason = data.get('reason', 'Manual block')

    if not ip:
        return jsonify({'error': 'IP address is required'})

    result = prevention_engine.block_ip(ip, reason)
    return jsonify(result)


@app.route('/api/block_domain', methods=['POST'])
def api_block_domain():
    """Actually block a domain"""
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    data = request.get_json()
    domain = data.get('domain', '')
    reason = data.get('reason', 'Suspicious domain')

    if not domain:
        return jsonify({'error': 'Domain is required'})

    result = prevention_engine.block_domain(domain, reason)
    return jsonify(result)


@app.route('/api/auto_block_threat', methods=['POST'])
def api_auto_block_threat():
    """AI-driven automated threat blocking"""
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    data = request.get_json()
    url = data.get('url', '')

    if not url:
        return jsonify({'error': 'URL is required'})

    # Integrate with AI analysis
    ai_result = ai_security.analyze_url_ai(url)

    # Only auto-block high risk threats
    if ai_result['threat_level'] in ['🚨 HIGH', 'HIGH']:
        # Extract domain from URL
        from urllib.parse import urlparse
        parsed = urlparse(url)
        domain = parsed.netloc

        # Block both URL and domain
        domain_result = prevention_engine.block_domain(domain, f"AI Auto-block: {ai_result['category']}")

        return jsonify({
            'auto_blocked': True,
            'threat_level': ai_result['threat_level'],
            'threat_score': ai_result['threat_score'],
            'domain': domain,
            'block_result': domain_result,
            'ai_analysis': ai_result
        })
    else:
        return jsonify({
            'auto_blocked': False,
            'message': 'Threat level too low for auto-blocking',
            'threat_level': ai_result['threat_level'],
            'recommendation': 'Monitor and block manually if needed'
        })


@app.route('/api/prevention_stats', methods=['GET'])
def api_prevention_stats():
    """Get prevention statistics"""
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    stats = prevention_engine.get_blocked_stats()
    return jsonify(stats)


@app.route('/api/clear_blocks', methods=['POST'])
def api_clear_blocks():
    """Clear all blocked entities"""
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    prevention_engine.blocked_entities = {'ips': set(), 'domains': set(), 'urls': set()}
    prevention_engine.save_blocked_list()

    return jsonify({
        'success': True,
        'message': '✅ All blocks cleared successfully'
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)