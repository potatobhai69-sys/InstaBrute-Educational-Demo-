#!/usr/bin/env python3
"""
Cybersecurity Educational Demo - Single File Version
⚠️ FOR EDUCATIONAL PURPOSES ONLY
"""

import sys
import webbrowser
from PySide2.QtCore import *
from PySide2.QtWidgets import *
from PySide2.QtGui import *

class EducationalSecurityTool(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle("🔒 Cybersecurity Educational Demo")
        self.setFixedSize(500, 700)
        
        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header = self.create_header()
        main_layout.addWidget(header)
        
        # Educational content
        education = self.create_education_section()
        main_layout.addWidget(education)
        
        # Demo section
        demo = self.create_demo_section()
        main_layout.addWidget(demo)
        
        # Security tips
        tips = self.create_tips_section()
        main_layout.addWidget(tips)
        
        # Resources
        resources = self.create_resources_section()
        main_layout.addWidget(resources)
        
        # Footer
        footer = self.create_footer()
        main_layout.addWidget(footer)
        
        self.setLayout(main_layout)
    
    def create_header(self):
        widget = QWidget()
        layout = QVBoxLayout()
        
        title = QLabel("Cybersecurity Awareness & Education")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            QLabel {
                font-size: 22px; 
                font-weight: bold; 
                color: #2c3e50;
                padding: 15px;
                background: qlineargradient(x1:0, y1:0, x1:1, y1:0,
                    stop:0 #3498db, stop:1 #2c3e50);
                color: white;
                border-radius: 10px;
            }
        """)
        
        subtitle = QLabel("Legal & Ethical Security Education Only")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("font-size: 14px; color: #7f8c8d; margin: 5px;")
        
        layout.addWidget(title)
        layout.addWidget(subtitle)
        widget.setLayout(layout)
        return widget
    
    def create_education_section(self):
        group = QGroupBox("📚 Educational Purpose")
        layout = QVBoxLayout()
        
        text = QTextEdit()
        text.setHtml("""
        <h3>About This Demonstration</h3>
        <p>This tool is designed for <b>educational purposes only</b> to teach:</p>
        <ul>
            <li>✅ GUI development with PySide2</li>
            <li>✅ Cybersecurity awareness principles</li>
            <li>✅ Ethical programming practices</li>
            <li>✅ Defensive security concepts</li>
        </ul>
        
        <h4>⚠️ Important Disclaimer:</h4>
        <p><b>All potentially harmful functionality has been removed.</b><br>
        This tool cannot and should not be used for unauthorized testing.</p>
        
        <h4>🎯 Learning Objectives:</h4>
        <ul>
            <li>Understand password security principles</li>
            <li>Learn about authentication best practices</li>
            <li>Explore ethical security testing guidelines</li>
        </ul>
        """)
        text.setReadOnly(True)
        text.setMaximumHeight(250)
        
        layout.addWidget(text)
        group.setLayout(layout)
        return group
    
    def create_demo_section(self):
        group = QGroupBox("🛡️ Security Concepts Demonstration")
        layout = QVBoxLayout()
        
        # Username input (disabled for safety)
        user_layout = QHBoxLayout()
        user_layout.addWidget(QLabel("Demo Username:"))
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("example@demo.com")
        self.username_input.setText("demo_user@example.com")
        self.username_input.setEnabled(False)
        user_layout.addWidget(self.username_input)
        layout.addLayout(user_layout)
        
        # Security type selection
        type_layout = QHBoxLayout()
        type_layout.addWidget(QLabel("Security Topic:"))
        self.demo_type = QComboBox()
        self.demo_type.addItems([
            "Password Strength Analysis",
            "Two-Factor Authentication", 
            "Encryption Basics",
            "Phishing Awareness",
            "Network Security"
        ])
        type_layout.addWidget(self.demo_type)
        layout.addLayout(type_layout)
        
        # Demo button
        self.demo_btn = QPushButton("🚀 Run Educational Demo")
        self.demo_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                font-weight: bold;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #2ecc71;
            }
        """)
        self.demo_btn.clicked.connect(self.run_educational_demo)
        layout.addWidget(self.demo_btn)
        
        # Results area
        self.results_display = QTextEdit()
        self.results_display.setPlaceholderText("Educational results will appear here...")
        self.results_display.setMaximumHeight(120)
        layout.addWidget(self.results_display)
        
        group.setLayout(layout)
        return group
    
    def create_tips_section(self):
        group = QGroupBox("💡 Cybersecurity Best Practices")
        layout = QVBoxLayout()
        
        tips = [
            "🔐 Use strong, unique passwords for each account",
            "📱 Enable two-factor authentication (2FA) everywhere",
            "🔄 Keep all software and systems updated", 
            "🎣 Be cautious of phishing emails and messages",
            "🗄️ Use a reputable password manager",
            "💾 Regularly backup important data",
            "🌐 Use VPN on public Wi-Fi networks",
            "👥 Educate team members about security"
        ]
        
        for tip in tips:
            label = QLabel(tip)
            label.setStyleSheet("padding: 5px;")
            layout.addWidget(label)
        
        group.setLayout(layout)
        return group
    
    def create_resources_section(self):
        group = QGroupBox("📖 Learning Resources")
        layout = QGridLayout()
        
        resources = [
            ("OWASP Foundation", "Open Web Application Security Project", "https://owasp.org"),
            ("CISA Cybersecurity", "US Cybersecurity Infrastructure Agency", "https://cisa.gov"),
            ("Khan Academy CS", "Free computer science courses", "https://khanacademy.org/computing"),
            ("Coursera Security", "Online security courses", "https://coursera.org"),
            ("TryHackMe", "Legal hacking practice", "https://tryhackme.com"),
            ("HackTheBox", "Authorized penetration testing", "https://hackthebox.com")
        ]
        
        for i, (name, desc, url) in enumerate(resources):
            btn = QPushButton(name)
            btn.setToolTip(desc)
            btn.clicked.connect(lambda checked, u=url: webbrowser.open(u))
            btn.setStyleSheet("QPushButton { padding: 8px; text-align: left; }")
            layout.addWidget(btn, i//2, i%2)
        
        group.setLayout(layout)
        return group
    
    def create_footer(self):
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Copyright
        copyright = QLabel("© 2024 Cybersecurity Education Demo - For Legal Educational Use Only")
        copyright.setAlignment(Qt.AlignCenter)
        copyright.setStyleSheet("color: #95a5a6; padding: 10px; background-color: #ecf0f1; border-radius: 5px;")
        
        # Social/educational links
        links_layout = QHBoxLayout()
        
        social_links = [
            ("🌐 OWASP", "https://owasp.org"),
            ("📚 Coursera", "https://coursera.org"),
            ("💼 LinkedIn Learning", "https://linkedin.com/learning"),
            ("🐙 GitHub Education", "https://education.github.com")
        ]
        
        for name, url in social_links:
            btn = QPushButton(name)
            btn.setMaximumWidth(120)
            btn.clicked.connect(lambda checked, u=url: webbrowser.open(u))
            links_layout.addWidget(btn)
        
        layout.addWidget(copyright)
        layout.addLayout(links_layout)
        widget.setLayout(layout)
        return widget
    
    def run_educational_demo(self):
        """Execute educational security demonstration"""
        topic = self.demo_type.currentText()
        username = self.username_input.text()
        
        demos = {
            "Password Strength Analysis": self.demo_password_strength,
            "Two-Factor Authentication": self.demo_2fa,
            "Encryption Basics": self.demo_encryption,
            "Phishing Awareness": self.demo_phishing,
            "Network Security": self.demo_network
        }
        
        result = demos.get(topic, self.demo_general)()
        self.display_results(result)
        
        # Show educational message
        QMessageBox.information(
            self, 
            "Educational Demonstration", 
            f"This demo shows {topic} concepts.\n\n"
            "Remember: Always obtain proper authorization\n"
            "for any security testing activities!"
        )
    
    def demo_password_strength(self):
        return """
🔐 PASSWORD STRENGTH ANALYSIS - EDUCATIONAL DEMO

Username: demo_user@example.com
Password: ************

STRENGTH ANALYSIS:
✓ Length: 14 characters (Good)
✓ Complexity: Mixed case, numbers, symbols (Excellent)  
✓ Uniqueness: Not found in breach databases (Good)
✓ Entropy: High (Very Strong)

RECOMMENDATIONS:
• Consider using a passphrase for easier memorization
• Enable two-factor authentication
• Use a password manager for unique passwords per site

SECURITY SCORE: 95/100 (Excellent)
"""
    
    def demo_2fa(self):
        return """
📱 TWO-FACTOR AUTHENTICATION DEMO

AUTHENTICATION STEPS:
1. Username/Password: demo_user@example.com
2. Second Factor: Mobile authenticator app
3. Biometric verification: Fingerprint/Face ID

BENEFITS:
• Protection against stolen passwords
• Defense against phishing attacks
• Compliance with security standards

IMPLEMENTATION TIPS:
• Use authenticator apps (Google Authenticator, Authy)
• Avoid SMS-based 2FA when possible
• Keep backup codes secure

SECURITY LEVEL: Enhanced (Recommended)
"""
    
    def demo_encryption(self):
        return """
🔒 ENCRYPTION BASICS DEMO

ENCRYPTION PROCESS:
Original: "Sensitive Data"
Encrypted: "U2Vuc2l0aXZlIERhdGE=" (Base64)
Key: AES-256 bit encryption

TYPES DEMONSTRATED:
• Symmetric: Same key for encryption/decryption
• Asymmetric: Public/Private key pairs
• Hashing: One-way encryption (passwords)

BEST PRACTICES:
• Use strong encryption algorithms (AES-256)
• Secure key management
• Regular key rotation
• Transport Layer Security (TLS)

SECURITY: Essential for data protection
"""
    
    def demo_phishing(self):
        return """
🎣 PHISHING AWARENESS DEMO

SUSPICIOUS EMAIL ANALYSIS:
From: "security@example-support.com" ❌
Subject: "Urgent: Account Verification Required" ⚠️
Links: http://fake-login.example.com ❌

RED FLAGS IDENTIFIED:
• Suspicious sender address
• Urgency creating pressure
• Non-HTTPS links
• Request for sensitive information

PROTECTION MEASURES:
• Verify sender authenticity
• Check URL before clicking
• Use email filtering tools
• Security awareness training

Verdict: HIGH RISK - Likely Phishing Attempt
"""
    
    def demo_network(self):
        return """
🌐 NETWORK SECURITY DEMO

NETWORK ANALYSIS:
• Connection: WPA3-Enterprise ✓
• VPN: Active (AES-256 encryption) ✓
• Firewall: Enabled and configured ✓
• Intrusion Detection: Monitoring active ✓

SECURITY MEASURES:
• Regular vulnerability scanning
• Network segmentation
• Access control policies
• Security monitoring

BEST PRACTICES:
• Use VPN on public networks
• Enable network encryption
• Regular security audits
• Employee training

SECURITY STATUS: Well Protected
"""
    
    def demo_general(self):
        return """
🛡️ GENERAL SECURITY AWARENESS

KEY PRINCIPLES DEMONSTRATED:
• Defense in Depth: Multiple security layers
• Least Privilege: Minimal access required
• Security by Design: Built-in protection
• Continuous Monitoring: Ongoing vigilance

ETHICAL GUIDELINES:
• Always obtain proper authorization
• Respect privacy and data protection laws
• Follow responsible disclosure practices
• Use knowledge for defensive security

EDUCATIONAL GOAL: Promote security awareness
and ethical practices in cybersecurity.
"""
    
    def display_results(self, content):
        """Display demo results with formatting"""
        self.results_display.setPlainText(content)
        
        # Auto-scroll to top
        cursor = self.results_display.textCursor()
        cursor.movePosition(QTextCursor.Start)
        self.results_display.setTextCursor(cursor)

def main():
    """Main application entry point"""
    
    # Create application
    app = QApplication(sys.argv)
    
    # Set application properties
    app.setApplicationName("Cybersecurity Educational Demo")
    app.setApplicationVersion("1.0")
    app.setOrganizationName("Security Education")
    
    # Show disclaimer
    disclaimer = QMessageBox()
    disclaimer.setWindowTitle("🔒 IMPORTANT - EDUCATIONAL USE ONLY")
    disclaimer.setIcon(QMessageBox.Information)
    disclaimer.setText("CYBERSECURITY EDUCATIONAL DEMONSTRATION")
    disclaimer.setInformativeText(
        "This software is for EDUCATIONAL PURPOSES ONLY.\n\n"
        "✅ Demonstrates GUI development and security concepts\n"
        "✅ Promotes cybersecurity awareness and best practices\n"
        "✅ Includes ethical guidelines and legal compliance\n\n"
        "🚫 All potentially harmful functionality has been removed\n"
        "🚫 Cannot be used for unauthorized testing or attacks\n\n"
        "By continuing, you agree to use this tool ethically and legally."
    )
    disclaimer.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
    
    if disclaimer.exec_() != QMessageBox.Ok:
        sys.exit(0)
    
    # Create and show main window
    window = EducationalSecurityTool()
    window.show()
    
    # Execute application
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
