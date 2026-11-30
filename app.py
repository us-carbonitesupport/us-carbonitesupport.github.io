from flask import Flask, render_template
from flask import render_template, abort

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html", title="Home")

@app.route("/about")
def about():
    return render_template("about.html", title="About Us")

@app.route("/login")
def login():
    return render_template("login.html", title="Login")

@app.route("/support")
def support():
    return render_template("support.html", title="Support")

@app.route("/terms")
def terms():
    return render_template("terms.html", title="Terms & Conditions")

@app.route("/privacy")
def privacy():
    return render_template("privacy.html", title="Privacy Policy")


# CARBONITE BLOG ARTICLES

articles = [
    {"title": "Carbonite Login", "slug": "carbonite-login", "category": "Login"},
    {"title": "Carbonite Sign In", "slug": "carbonite-sign-in", "category": "Login"},
    {"title": "Carbonite Sign Up", "slug": "carbonite-sign-up", "category": "Account"},
    {"title": "Carbonite Create Account", "slug": "carbonite-create-account", "category": "Account"},
    {"title": "Carbonite Account Registration", "slug": "carbonite-account-registration", "category": "Account"},
    {"title": "Carbonite Account Activation", "slug": "carbonite-account-activation", "category": "Account"},
    {"title": "Carbonite Activation Code", "slug": "carbonite-activation-code", "category": "Account"},
    {"title": "Carbonite Software Download", "slug": "carbonite-software-download", "category": "Download"},
    {"title": "Carbonite Free Download", "slug": "carbonite-free-download", "category": "Download"},
    {"title": "Carbonite Software Installation", "slug": "carbonite-software-installation", "category": "Installation"},
    {"title": "Carbonite Install Guide", "slug": "carbonite-install-guide", "category": "Installation"},
    {"title": "Carbonite Customer Care", "slug": "carbonite-customer-care", "category": "Support"},
    {"title": "Carbonite Customer Service", "slug": "carbonite-customer-service", "category": "Support"},
    {"title": "Carbonite Support Contact", "slug": "carbonite-support-contact", "category": "Support"},
    {"title": "Carbonite Technical Support", "slug": "carbonite-technical-support", "category": "Support"},
    {"title": "Carbonite Login Not Working", "slug": "carbonite-login-not-working", "category": "Troubleshooting"},
    {"title": "Carbonite Login Problems", "slug": "carbonite-login-problems", "category": "Troubleshooting"},
    {"title": "Carbonite Sign In Issues", "slug": "carbonite-sign-in-issues", "category": "Troubleshooting"},
    {"title": "Carbonite Account Setup", "slug": "carbonite-account-setup", "category": "Account"},
    {"title": "Carbonite Backup Setup", "slug": "carbonite-backup-setup", "category": "Backup"},
    {"title": "Carbonite Password Reset", "slug": "carbonite-password-reset", "category": "Account"},
    {"title": "Carbonite Forgot Password", "slug": "carbonite-forgot-password", "category": "Account"},
    {"title": "Carbonite Password Recovery", "slug": "carbonite-password-recovery", "category": "Account"},
    {"title": "Carbonite Change Password", "slug": "carbonite-change-password", "category": "Account"},
    {"title": "Carbonite Password Issues", "slug": "carbonite-password-issues", "category": "Troubleshooting"},
    {"title": "Carbonite Email Verification", "slug": "carbonite-email-verification", "category": "Account"},
    {"title": "Carbonite Account Verification", "slug": "carbonite-account-verification", "category": "Account"},
    {"title": "Carbonite Account Recovery", "slug": "carbonite-account-recovery", "category": "Account"},
    {"title": "Carbonite Account Access", "slug": "carbonite-account-access", "category": "Account"},
    {"title": "Carbonite Login Credentials", "slug": "carbonite-login-credentials", "category": "Login"},
    {"title": "Carbonite Desktop Installation", "slug": "carbonite-desktop-installation", "category": "Installation"},
    {"title": "Carbonite Windows Download", "slug": "carbonite-windows-download", "category": "Download"},
    {"title": "Carbonite Mac Download", "slug": "carbonite-mac-download", "category": "Download"},
    {"title": "Carbonite Application Setup", "slug": "carbonite-application-setup", "category": "Installation"},
    {"title": "Carbonite Software Update", "slug": "carbonite-software-update", "category": "Installation"},
    {"title": "Carbonite Subscription Activation", "slug": "carbonite-subscription-activation", "category": "Account"},
    {"title": "Carbonite Backup Configuration", "slug": "carbonite-backup-configuration", "category": "Backup"},
    {"title": "Carbonite Secure Login", "slug": "carbonite-secure-login", "category": "Login"},
    {"title": "Carbonite Two Factor Authentication", "slug": "carbonite-two-factor-authentication", "category": "Security"},
    {"title": "Carbonite Verification Code", "slug": "carbonite-verification-code", "category": "Security"},
    {"title": "Carbonite Account Locked", "slug": "carbonite-account-locked", "category": "Troubleshooting"},
    {"title": "Carbonite Login Error", "slug": "carbonite-login-error", "category": "Troubleshooting"},
    {"title": "Carbonite Installation Problems", "slug": "carbonite-installation-problems", "category": "Troubleshooting"},
    {"title": "Carbonite Download Problems", "slug": "carbonite-download-problems", "category": "Troubleshooting"},
    {"title": "Carbonite Backup Not Working", "slug": "carbonite-backup-not-working", "category": "Troubleshooting"},
    {"title": "Carbonite Customer Help", "slug": "carbonite-customer-help", "category": "Support"},
    {"title": "Carbonite Setup Assistance", "slug": "carbonite-setup-assistance", "category": "Support"},
    {"title": "Carbonite Account Support", "slug": "carbonite-account-support", "category": "Support"},
]


@app.route('/blog')
def blog():
    return render_template('blog.html', articles=articles)


@app.route('/blog/<slug>')
def article(slug):
    valid_slugs = {item["slug"] for item in articles}

    if slug not in valid_slugs:
        abort(404)

    return render_template(f'articles/{slug}.html')


if __name__ == "__main__":
    app.run(debug=True ,port=8000)