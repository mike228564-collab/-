from flask import Flask, render_template_string, request, jsonify
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

# ============================================
# НАСТРОЙКИ ДЛЯ ОТПРАВКИ ПИСЕМ
# ============================================
EMAIL_SENDER = "mike228564@gmail.com"
EMAIL_PASSWORD = "awxo uobw bvwx xvls"
EMAIL_RECEIVER = "mike228564@gmail.com"


def send_email(name, email, message):
    """Отправляет письмо на твою почту"""
    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_SENDER
        msg['To'] = EMAIL_RECEIVER
        msg['Subject'] = f"Новая заявка с портфолио от {name}"

        body = f"""
        📩 НОВАЯ ЗАЯВКА С ПОРТФОЛИО

        👤 Имя: {name}
        📧 Email: {email}
        💬 Сообщение:
        {message}

        --------------------------------
        Отправлено с сайта-портфолио Майк Ян
        """

        msg.attach(MIMEText(body, 'plain', 'utf-8'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()

        return True
    except Exception as e:
        print(f"Ошибка отправки: {e}")
        return False


# ============================================

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Майк Ян | Портфолио</title>
    <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,700;1,500&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        html {
            scroll-behavior: smooth;
        }

        body {
            width: 100%;
            min-height: 100vh;
            background: #0b0d15;
            font-family: 'Space Grotesk', sans-serif;
            color: #e5e9f0;
            overflow-x: hidden;
        }

        .bg-wrapper {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: 0;
            background: 
                radial-gradient(ellipse at 10% 20%, rgba(120, 80, 255, 0.15) 0%, transparent 50%),
                radial-gradient(ellipse at 90% 80%, rgba(255, 70, 150, 0.12) 0%, transparent 50%),
                radial-gradient(ellipse at 50% 50%, rgba(20, 30, 60, 0.8) 0%, #0b0d15 100%);
            overflow: hidden;
        }

        .bg-wrapper::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: 
                radial-gradient(circle at 30% 40%, rgba(100, 70, 255, 0.08) 0%, transparent 40%),
                radial-gradient(circle at 70% 60%, rgba(255, 70, 150, 0.06) 0%, transparent 40%);
            animation: rotateBg 60s linear infinite;
        }

        @keyframes rotateBg {
            0% { transform: rotate(0deg) scale(1); }
            100% { transform: rotate(360deg) scale(1.3); }
        }

        .particles {
            position: absolute;
            width: 100%;
            height: 100%;
            overflow: hidden;
        }

        .particle {
            position: absolute;
            border-radius: 50%;
            animation: floatParticle linear infinite;
            opacity: 0.3;
        }

        .particle:nth-child(1) { width: 4px; height: 4px; left: 5%; top: 15%; animation-duration: 20s; background: rgba(167, 139, 250, 0.3); }
        .particle:nth-child(2) { width: 7px; height: 7px; left: 85%; top: 10%; animation-duration: 25s; background: rgba(255, 70, 150, 0.2); }
        .particle:nth-child(3) { width: 3px; height: 3px; left: 45%; top: 75%; animation-duration: 18s; background: rgba(167, 139, 250, 0.4); }
        .particle:nth-child(4) { width: 6px; height: 6px; left: 25%; top: 85%; animation-duration: 30s; background: rgba(100, 200, 255, 0.2); }
        .particle:nth-child(5) { width: 5px; height: 5px; left: 95%; top: 55%; animation-duration: 22s; background: rgba(167, 139, 250, 0.3); }
        .particle:nth-child(6) { width: 8px; height: 8px; left: 65%; top: 25%; animation-duration: 28s; background: rgba(255, 200, 100, 0.15); }

        @keyframes floatParticle {
            0% { transform: translateY(0) translateX(0) scale(1); opacity: 0.2; }
            25% { transform: translateY(-100px) translateX(50px) scale(1.3); opacity: 0.6; }
            50% { transform: translateY(-180px) translateX(-30px) scale(0.7); opacity: 0.3; }
            75% { transform: translateY(-80px) translateX(70px) scale(1.2); opacity: 0.5; }
            100% { transform: translateY(0) translateX(0) scale(1); opacity: 0.2; }
        }

        .menu-toggle {
            position: fixed;
            top: 30px;
            left: 30px;
            z-index: 1000;
            cursor: pointer;
            background: rgba(20, 24, 38, 0.8);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            padding: 14px 16px;
            display: flex;
            flex-direction: column;
            gap: 5px;
            transition: all 0.3s ease;
            width: 54px;
            align-items: center;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.4);
        }

        .menu-toggle:hover {
            background: rgba(30, 34, 58, 0.9);
            border-color: rgba(167, 139, 250, 0.3);
            transform: scale(1.05);
        }

        .menu-toggle .bar {
            display: block;
            width: 28px;
            height: 2.5px;
            background: #e5e9f0;
            border-radius: 4px;
            transition: all 0.3s ease;
        }

        .menu-toggle.active .bar:nth-child(1) {
            transform: translateY(8px) rotate(45deg);
            background: #a78bfa;
        }

        .menu-toggle.active .bar:nth-child(2) {
            opacity: 0;
            transform: scale(0);
        }

        .menu-toggle.active .bar:nth-child(3) {
            transform: translateY(-7px) rotate(-45deg);
            background: #a78bfa;
        }

        .side-menu {
            position: fixed;
            top: 0;
            left: -420px;
            width: 380px;
            max-width: 85vw;
            height: 100vh;
            background: rgba(12, 14, 28, 0.95);
            backdrop-filter: blur(25px);
            -webkit-backdrop-filter: blur(25px);
            border-right: 1px solid rgba(255, 255, 255, 0.06);
            box-shadow: 10px 0 60px rgba(0, 0, 0, 0.8);
            padding: 100px 35px 40px;
            transition: left 0.4s cubic-bezier(0.22, 1, 0.36, 1);
            z-index: 999;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
        }

        .side-menu.open {
            left: 0;
        }

        .side-menu::-webkit-scrollbar {
            width: 4px;
        }
        .side-menu::-webkit-scrollbar-track {
            background: rgba(255,255,255,0.02);
        }
        .side-menu::-webkit-scrollbar-thumb {
            background: rgba(167, 139, 250, 0.3);
            border-radius: 4px;
        }

        .side-menu .menu-profile {
            text-align: center;
            margin-bottom: 35px;
            padding-bottom: 25px;
            border-bottom: 1px solid rgba(255,255,255,0.05);
        }

        .side-menu .menu-profile .avatar {
            width: 80px;
            height: 80px;
            border-radius: 50%;
            background: linear-gradient(135deg, #7c6df0, #a78bfa);
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 12px;
            font-size: 32px;
            color: #fff;
            box-shadow: 0 8px 30px rgba(124, 109, 240, 0.3);
        }

        .side-menu .menu-profile .menu-name {
            font-size: 24px;
            font-weight: 600;
            color: #eef3ff;
            letter-spacing: -0.5px;
        }

        .side-menu .menu-profile .menu-age {
            font-size: 14px;
            color: #a5b3d1;
            margin-top: 4px;
        }

        .side-menu .menu-profile .menu-age i {
            color: #a78bfa;
            margin-right: 6px;
        }

        .side-menu .menu-item {
            display: flex;
            align-items: center;
            gap: 16px;
            padding: 14px 16px;
            border-radius: 12px;
            color: #c8d0e0;
            text-decoration: none;
            font-size: 16px;
            font-weight: 400;
            transition: all 0.25s ease;
            cursor: pointer;
            margin-bottom: 4px;
            border: 1px solid transparent;
        }

        .side-menu .menu-item:hover {
            background: rgba(167, 139, 250, 0.08);
            color: #eef3ff;
            border-color: rgba(167, 139, 250, 0.1);
            transform: translateX(6px);
        }

        .side-menu .menu-item i {
            width: 28px;
            color: #a78bfa;
            font-size: 18px;
        }

        .side-menu .menu-item .menu-phone {
            margin-left: auto;
            font-family: 'Playfair Display', serif;
            font-size: 18px;
            color: #a78bfa;
            letter-spacing: 0.5px;
        }

        .side-menu .menu-item.experience-btn {
            background: rgba(167, 139, 250, 0.12);
            border-color: rgba(167, 139, 250, 0.2);
            margin-top: 12px;
            justify-content: center;
            font-weight: 500;
            color: #a78bfa;
        }

        .side-menu .menu-item.experience-btn:hover {
            background: rgba(167, 139, 250, 0.2);
            border-color: rgba(167, 139, 250, 0.4);
            transform: translateX(0) scale(1.02);
        }

        .side-menu .menu-item.experience-btn i {
            color: #fbbf24;
        }

        .overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.5);
            z-index: 998;
            opacity: 0;
            visibility: hidden;
            transition: all 0.3s ease;
            backdrop-filter: blur(4px);
        }

        .overlay.active {
            opacity: 1;
            visibility: visible;
        }

        .container {
            position: relative;
            z-index: 1;
            max-width: 1300px;
            width: 100%;
            margin: 0 auto;
            padding: 20px 30px 40px;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }

        .hero-card {
            flex: 1;
            background: rgba(20, 24, 38, 0.7);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border-radius: 3rem;
            padding: 3.5rem 3.5rem 3rem;
            border: 1px solid rgba(255, 255, 255, 0.05);
            box-shadow: 0 30px 80px rgba(0, 0, 0, 0.6), 0 0 0 1px rgba(255, 255, 255, 0.02);
            transition: all 0.4s ease;
            display: flex;
            flex-direction: column;
        }

        .hero-card:hover {
            border-color: rgba(120, 90, 255, 0.2);
            box-shadow: 0 40px 100px rgba(80, 40, 255, 0.08);
        }

        .header {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            flex-wrap: wrap;
            margin-bottom: 2rem;
            border-bottom: 1px solid rgba(255,255,255,0.04);
            padding-bottom: 1.8rem;
            padding-left: 70px;
        }

        .name-title h1 {
            font-size: 4.2rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            background: linear-gradient(135deg, #f0e9ff 0%, #a78bfa 80%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            line-height: 1;
        }

        .name-title .badge {
            font-size: 1rem;
            font-weight: 400;
            color: #a5b3d1;
            margin-top: 0.5rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .badge i {
            color: #7c6df0;
        }

        .contact-info {
            text-align: right;
            background: rgba(255,255,255,0.03);
            padding: 1rem 2rem;
            border-radius: 60px;
            border: 1px solid rgba(255,255,255,0.06);
            backdrop-filter: blur(4px);
        }

        .contact-info .phone {
            font-size: 1.6rem;
            font-weight: 600;
            color: #d4dfff;
            letter-spacing: 0.5px;
        }

        .contact-info .phone i {
            color: #7c6df0;
            margin-right: 10px;
        }

        .contact-info .label {
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 2px;
            color: #7a89b0;
            display: block;
            margin-top: 2px;
        }

        .counter-section {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 1.5rem;
            margin-bottom: 2.5rem;
            padding: 1.5rem;
            background: rgba(255,255,255,0.02);
            border-radius: 2rem;
            border: 1px solid rgba(255,255,255,0.04);
        }

        .counter-item {
            text-align: center;
            padding: 0.5rem;
        }

        .counter-item .counter-number {
            font-size: 3rem;
            font-weight: 700;
            background: linear-gradient(135deg, #f0e9ff 0%, #a78bfa 80%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            line-height: 1;
        }

        .counter-item .counter-label {
            font-size: 0.9rem;
            color: #a5b3d1;
            margin-top: 6px;
            font-weight: 300;
        }

        .counter-item .counter-icon {
            font-size: 1.8rem;
            color: #7c6df0;
            margin-bottom: 4px;
        }

        .filter-buttons {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-bottom: 1.5rem;
        }

        .filter-btn {
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.06);
            color: #a5b3d1;
            padding: 8px 20px;
            border-radius: 40px;
            font-size: 0.85rem;
            font-weight: 400;
            cursor: pointer;
            transition: all 0.3s ease;
            font-family: 'Space Grotesk', sans-serif;
        }

        .filter-btn:hover {
            background: rgba(167, 139, 250, 0.08);
            border-color: rgba(167, 139, 250, 0.2);
            color: #eef3ff;
        }

        .filter-btn.active {
            background: rgba(167, 139, 250, 0.15);
            border-color: rgba(167, 139, 250, 0.3);
            color: #a78bfa;
        }

        .about-section {
            margin-bottom: 2rem;
            padding: 1.5rem 2rem;
            background: rgba(255,255,255,0.02);
            border-radius: 2rem;
            border-left: 3px solid #7c6df0;
        }

        .about-section p {
            font-size: 1.15rem;
            font-weight: 300;
            color: #c8d0e0;
            line-height: 1.7;
        }

        .about-section span {
            color: #a78bfa;
            font-weight: 400;
        }

        .projects-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1rem;
            flex-wrap: wrap;
            gap: 1rem;
        }

        .projects-header h2 {
            font-weight: 400;
            font-size: 1.8rem;
            letter-spacing: -0.5px;
        }

        .projects-header h2 i {
            color: #7c6df0;
            margin-right: 12px;
        }

        .projects-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 2rem;
            margin-bottom: 1.5rem;
            flex: 1;
        }

        .project-item {
            background: rgba(12, 15, 28, 0.6);
            backdrop-filter: blur(4px);
            padding: 2rem 1.8rem;
            border-radius: 2rem;
            border: 1px solid rgba(255,255,255,0.04);
            transition: all 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
            box-shadow: 0 10px 30px -10px rgba(0,0,0,0.5);
            position: relative;
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }

        .project-item::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: radial-gradient(circle at 0% 0%, rgba(100, 70, 255, 0.06) 0%, transparent 70%);
            pointer-events: none;
        }

        .project-item:hover {
            transform: translateY(-8px) scale(1.01);
            border-color: rgba(140, 110, 255, 0.4);
            background: rgba(22, 26, 45, 0.8);
            box-shadow: 0 25px 50px -12px rgba(80, 40, 255, 0.25);
        }

        .project-item .project-img {
            width: 100%;
            height: 180px;
            border-radius: 1.2rem;
            overflow: hidden;
            margin-bottom: 1rem;
            background: #1a1d2e;
            border: 1px solid rgba(255,255,255,0.05);
        }

        .project-item .project-img img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            display: block;
            transition: transform 0.4s ease;
        }

        .project-item:hover .project-img img {
            transform: scale(1.05);
        }

        .project-item .emoji {
            font-size: 2rem;
            display: block;
            margin-bottom: 0.4rem;
        }

        .project-item h3 {
            font-size: 1.5rem;
            font-weight: 600;
            margin-bottom: 0.4rem;
            color: #eef3ff;
            letter-spacing: -0.3px;
        }

        .project-item p {
            color: #b1c2e0;
            font-weight: 300;
            line-height: 1.6;
            font-size: 0.95rem;
            margin-bottom: 0.8rem;
            flex: 1;
        }

        .project-item .tech {
            display: inline-block;
            background: rgba(100, 70, 255, 0.15);
            padding: 0.3rem 1rem;
            border-radius: 40px;
            font-size: 0.75rem;
            font-weight: 400;
            color: #b7aaff;
            border: 1px solid rgba(100, 70, 255, 0.15);
            letter-spacing: 0.3px;
            align-self: flex-start;
        }

        .project-item .project-link {
            display: inline-block;
            margin-top: 0.8rem;
            color: #a78bfa;
            font-weight: 500;
            text-decoration: none;
            border-bottom: 2px solid transparent;
            transition: 0.2s;
            font-size: 0.95rem;
            align-self: flex-start;
        }

        .project-item .project-link i {
            margin-left: 6px;
            transition: 0.2s;
        }

        .project-item .project-link:hover {
            color: #c4b5fd;
            border-bottom-color: #7c6df0;
        }

        .project-item .project-link:hover i {
            transform: translateX(4px);
        }

        .project-item .show-code-btn-project {
            background: rgba(167, 139, 250, 0.08);
            border: 1px solid rgba(167, 139, 250, 0.15);
            color: #b7aaff;
            padding: 8px 18px;
            border-radius: 40px;
            font-size: 0.8rem;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.3s ease;
            font-family: 'Space Grotesk', sans-serif;
            display: inline-flex;
            align-items: center;
            gap: 8px;
            margin-top: 0.5rem;
            align-self: flex-start;
        }

        .project-item .show-code-btn-project:hover {
            background: rgba(167, 139, 250, 0.15);
            border-color: rgba(167, 139, 250, 0.3);
            transform: scale(1.02);
        }

        .project-item .show-code-btn-project i {
            font-size: 0.9rem;
        }

        .project-item.hidden {
            display: none;
        }

        .code-btn-wrapper {
            display: flex;
            justify-content: center;
            margin-top: 0.5rem;
            margin-bottom: 0.5rem;
        }

        .show-code-btn {
            background: rgba(167, 139, 250, 0.12);
            border: 1px solid rgba(167, 139, 250, 0.2);
            color: #c4b5fd;
            padding: 14px 36px;
            border-radius: 60px;
            font-size: 1rem;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.3s ease;
            font-family: 'Space Grotesk', sans-serif;
            display: inline-flex;
            align-items: center;
            gap: 12px;
        }

        .show-code-btn:hover {
            background: rgba(167, 139, 250, 0.2);
            border-color: rgba(167, 139, 250, 0.4);
            transform: scale(1.03);
            box-shadow: 0 0 40px rgba(167, 139, 250, 0.08);
        }

        .show-code-btn i {
            font-size: 1.1rem;
        }

        .reviews-section {
            margin-top: 2.5rem;
            padding: 2.5rem 2.5rem;
            background: rgba(255,255,255,0.02);
            border-radius: 2.5rem;
            border: 1px solid rgba(255,255,255,0.04);
        }

        .reviews-section .reviews-header {
            text-align: center;
            margin-bottom: 2rem;
        }

        .reviews-section .reviews-header h2 {
            font-size: 2.2rem;
            font-weight: 600;
            background: linear-gradient(135deg, #f0e9ff 0%, #a78bfa 80%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -0.5px;
        }

        .reviews-section .reviews-header .reviews-subtitle {
            color: #7a89b0;
            font-size: 0.95rem;
            margin-top: 6px;
        }

        .reviews-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 1.5rem;
        }

        .review-item {
            background: rgba(12, 15, 28, 0.5);
            padding: 1.8rem;
            border-radius: 1.8rem;
            border: 1px solid rgba(255,255,255,0.04);
            transition: all 0.3s ease;
        }

        .review-item:hover {
            border-color: rgba(167, 139, 250, 0.15);
            transform: translateY(-4px);
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }

        .review-item .review-stars {
            color: #f5c34b;
            font-size: 1.1rem;
            margin-bottom: 8px;
            letter-spacing: 2px;
        }

        .review-item .review-text {
            color: #c8d0e0;
            font-size: 0.95rem;
            line-height: 1.7;
            font-weight: 300;
            margin-bottom: 12px;
        }

        .review-item .review-author {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .review-item .review-author .author-avatar {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            background: linear-gradient(135deg, #7c6df0, #a78bfa);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 16px;
            color: #fff;
            font-weight: 600;
        }

        .review-item .review-author .author-info {
            flex: 1;
        }

        .review-item .review-author .author-name {
            color: #eef3ff;
            font-weight: 500;
            font-size: 0.95rem;
        }

        .review-item .review-author .author-role {
            color: #7a89b0;
            font-size: 0.8rem;
        }

        .contact-form-section {
            margin-top: 2.5rem;
            padding: 2.5rem 2.5rem;
            background: rgba(255,255,255,0.02);
            border-radius: 2.5rem;
            border: 1px solid rgba(255,255,255,0.04);
        }

        .contact-form-section .form-header {
            text-align: center;
            margin-bottom: 2rem;
        }

        .contact-form-section .form-header h2 {
            font-size: 2.2rem;
            font-weight: 600;
            background: linear-gradient(135deg, #f0e9ff 0%, #a78bfa 80%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -0.5px;
        }

        .contact-form-section .form-header .form-subtitle {
            color: #7a89b0;
            font-size: 0.95rem;
            margin-top: 6px;
        }

        .contact-form {
            max-width: 600px;
            margin: 0 auto;
            display: flex;
            flex-direction: column;
            gap: 1.2rem;
        }

        .contact-form .form-group {
            display: flex;
            flex-direction: column;
            gap: 6px;
        }

        .contact-form .form-group label {
            font-size: 0.85rem;
            color: #a5b3d1;
            font-weight: 400;
        }

        .contact-form .form-group label i {
            color: #7c6df0;
            margin-right: 8px;
        }

        .contact-form .form-group input,
        .contact-form .form-group textarea {
            background: rgba(12, 15, 28, 0.6);
            border: 1px solid rgba(255,255,255,0.06);
            border-radius: 1rem;
            padding: 14px 18px;
            color: #e5e9f0;
            font-size: 1rem;
            font-family: 'Space Grotesk', sans-serif;
            transition: all 0.3s ease;
            outline: none;
        }

        .contact-form .form-group input:focus,
        .contact-form .form-group textarea:focus {
            border-color: rgba(167, 139, 250, 0.3);
            box-shadow: 0 0 20px rgba(167, 139, 250, 0.05);
            background: rgba(12, 15, 28, 0.8);
        }

        .contact-form .form-group input::placeholder,
        .contact-form .form-group textarea::placeholder {
            color: #6c7fa0;
            font-weight: 300;
        }

        .contact-form .form-group textarea {
            min-height: 120px;
            resize: vertical;
        }

        .contact-form .submit-btn {
            background: linear-gradient(135deg, #7c6df0, #a78bfa);
            border: none;
            color: #fff;
            padding: 16px 32px;
            border-radius: 60px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            font-family: 'Space Grotesk', sans-serif;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 12px;
            margin-top: 0.5rem;
        }

        .contact-form .submit-btn:hover {
            transform: scale(1.02);
            box-shadow: 0 8px 30px rgba(124, 109, 240, 0.3);
        }

        .contact-form .submit-btn:active {
            transform: scale(0.98);
        }

        .contact-form .submit-btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }

        .form-success {
            display: none;
            text-align: center;
            padding: 2rem;
            color: #6ee7b7;
            font-size: 1.1rem;
        }

        .form-success i {
            font-size: 3rem;
            display: block;
            margin-bottom: 1rem;
            color: #6ee7b7;
        }

        .form-success.show {
            display: block;
        }

        .form-error {
            display: none;
            text-align: center;
            padding: 1.5rem;
            color: #f87171;
            font-size: 1rem;
            background: rgba(248, 113, 113, 0.05);
            border-radius: 1rem;
            border: 1px solid rgba(248, 113, 113, 0.1);
        }

        .form-error.show {
            display: block;
        }

        .form-error i {
            font-size: 2rem;
            display: block;
            margin-bottom: 0.5rem;
        }

        .experience-section {
            margin-top: 2.5rem;
            padding: 2.5rem 2.5rem;
            background: rgba(255,255,255,0.02);
            border-radius: 2.5rem;
            border: 1px solid rgba(255,255,255,0.04);
            scroll-margin-top: 30px;
        }

        .experience-section .exp-header {
            text-align: center;
            margin-bottom: 1.8rem;
        }

        .experience-section .exp-header h2 {
            font-size: 2.2rem;
            font-weight: 600;
            background: linear-gradient(135deg, #f0e9ff 0%, #a78bfa 80%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -0.5px;
        }

        .experience-section .exp-header .exp-subtitle {
            color: #7a89b0;
            font-size: 0.95rem;
            margin-top: 6px;
        }

        .experience-section .exp-content {
            max-width: 800px;
            margin: 0 auto;
            background: rgba(12, 15, 28, 0.4);
            padding: 2rem 2.5rem;
            border-radius: 1.8rem;
            border: 1px solid rgba(255,255,255,0.04);
            position: relative;
        }

        .experience-section .exp-content::before {
            content: '"';
            font-size: 4rem;
            color: rgba(167, 139, 250, 0.15);
            position: absolute;
            top: -10px;
            left: 20px;
            font-family: 'Playfair Display', serif;
        }

        .experience-section .exp-content p {
            font-size: 1.1rem;
            line-height: 2;
            color: #c8d0e0;
            font-weight: 300;
            text-align: justify;
        }

        .experience-section .exp-content .highlight {
            color: #a78bfa;
            font-weight: 500;
        }

        .experience-section .exp-content .highlight-gold {
            color: #fbbf24;
            font-weight: 500;
        }

        .experience-section .exp-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            justify-content: center;
            margin-top: 1.5rem;
        }

        .experience-section .exp-tags span {
            background: rgba(167, 139, 250, 0.08);
            padding: 0.4rem 1.2rem;
            border-radius: 40px;
            font-size: 0.8rem;
            color: #b7aaff;
            border: 1px solid rgba(167, 139, 250, 0.1);
            letter-spacing: 0.3px;
        }

        /* Модальное окно с кодом проекта */
        .code-modal-project {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.85);
            backdrop-filter: blur(12px);
            z-index: 9998;
            display: none;
            align-items: center;
            justify-content: center;
            padding: 30px;
            animation: fadeInModal 0.3s ease;
        }

        .code-modal-project.active {
            display: flex;
        }

        .code-modal-project .code-modal-content {
            background: #141624;
            border-radius: 2rem;
            padding: 2rem;
            max-width: 850px;
            width: 100%;
            max-height: 80vh;
            overflow-y: auto;
            border: 1px solid rgba(167, 139, 250, 0.15);
            box-shadow: 0 30px 80px rgba(0, 0, 0, 0.8);
            position: relative;
        }

        .code-modal-project .code-modal-content::-webkit-scrollbar {
            width: 6px;
        }
        .code-modal-project .code-modal-content::-webkit-scrollbar-track {
            background: #1a1d2e;
            border-radius: 10px;
        }
        .code-modal-project .code-modal-content::-webkit-scrollbar-thumb {
            background: #7c6df0;
            border-radius: 10px;
        }

        .code-modal-project .code-modal-content .modal-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1rem;
        }

        .code-modal-project .code-modal-content .modal-header h3 {
            color: #eef3ff;
            font-weight: 500;
            font-size: 1.2rem;
        }

        .code-modal-project .code-modal-content .modal-header h3 i {
            color: #7c6df0;
            margin-right: 10px;
        }

        .code-modal-project .code-modal-content .modal-close {
            background: rgba(255,255,255,0.05);
            border: none;
            color: #a5b3d1;
            font-size: 1.3rem;
            cursor: pointer;
            padding: 8px 14px;
            border-radius: 40px;
            transition: 0.2s;
        }

        .code-modal-project .code-modal-content .modal-close:hover {
            background: rgba(255,255,255,0.1);
            color: #fff;
        }

        .code-modal-project .code-modal-content pre {
            background: #0b0d15;
            border-radius: 1.2rem;
            padding: 1.5rem;
            overflow-x: auto;
            font-size: 0.78rem;
            line-height: 1.6;
            color: #c8d0e0;
            font-family: 'Courier New', monospace;
            border: 1px solid rgba(255,255,255,0.05);
            margin: 0;
            max-height: 55vh;
            overflow-y: auto;
        }

        .code-modal-project .code-modal-content pre::-webkit-scrollbar {
            width: 4px;
        }
        .code-modal-project .code-modal-content pre::-webkit-scrollbar-track {
            background: transparent;
        }
        .code-modal-project .code-modal-content pre::-webkit-scrollbar-thumb {
            background: rgba(167, 139, 250, 0.3);
            border-radius: 4px;
        }

        .code-modal-project .code-modal-content pre .comment { color: #6c7fa0; }
        .code-modal-project .code-modal-content pre .keyword { color: #a78bfa; }
        .code-modal-project .code-modal-content pre .string { color: #6ee7b7; }
        .code-modal-project .code-modal-content pre .function { color: #fbbf24; }
        .code-modal-project .code-modal-content pre .number { color: #f472b6; }
        .code-modal-project .code-modal-content pre .tag { color: #f87171; }
        .code-modal-project .code-modal-content pre .attr { color: #60a5fa; }

        .code-modal-project .code-timer-project {
            text-align: center;
            margin-top: 1rem;
            color: #6c7fa0;
            font-size: 0.8rem;
        }

        .code-modal-project .code-timer-project span {
            color: #a78bfa;
            font-weight: 600;
        }

        .code-modal {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.85);
            backdrop-filter: blur(12px);
            z-index: 9999;
            display: none;
            align-items: center;
            justify-content: center;
            padding: 30px;
            animation: fadeInModal 0.3s ease;
        }

        .code-modal.active {
            display: flex;
        }

        @keyframes fadeInModal {
            from { opacity: 0; transform: scale(0.95); }
            to { opacity: 1; transform: scale(1); }
        }

        .code-modal .code-modal-content {
            background: #141624;
            border-radius: 2rem;
            padding: 2.5rem;
            max-width: 800px;
            width: 100%;
            max-height: 80vh;
            overflow-y: auto;
            border: 1px solid rgba(167, 139, 250, 0.15);
            box-shadow: 0 30px 80px rgba(0, 0, 0, 0.8);
            position: relative;
        }

        .code-modal .code-modal-content::-webkit-scrollbar {
            width: 6px;
        }
        .code-modal .code-modal-content::-webkit-scrollbar-track {
            background: #1a1d2e;
            border-radius: 10px;
        }
        .code-modal .code-modal-content::-webkit-scrollbar-thumb {
            background: #7c6df0;
            border-radius: 10px;
        }

        .code-modal .code-modal-content .modal-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1.5rem;
        }

        .code-modal .code-modal-content .modal-header h3 {
            color: #eef3ff;
            font-weight: 500;
            font-size: 1.3rem;
        }

        .code-modal .code-modal-content .modal-header h3 i {
            color: #7c6df0;
            margin-right: 10px;
        }

        .code-modal .code-modal-content .modal-close {
            background: rgba(255,255,255,0.05);
            border: none;
            color: #a5b3d1;
            font-size: 1.3rem;
            cursor: pointer;
            padding: 8px 14px;
            border-radius: 40px;
            transition: 0.2s;
        }

        .code-modal .code-modal-content .modal-close:hover {
            background: rgba(255,255,255,0.1);
            color: #fff;
        }

        .code-modal .code-modal-content pre {
            background: #0b0d15;
            border-radius: 1.2rem;
            padding: 1.8rem;
            overflow-x: auto;
            font-size: 0.82rem;
            line-height: 1.7;
            color: #c8d0e0;
            font-family: 'Courier New', monospace;
            border: 1px solid rgba(255,255,255,0.05);
            margin: 0;
        }

        .code-modal .code-modal-content pre .comment { color: #6c7fa0; }
        .code-modal .code-modal-content pre .keyword { color: #a78bfa; }
        .code-modal .code-modal-content pre .string { color: #6ee7b7; }
        .code-modal .code-modal-content pre .function { color: #fbbf24; }
        .code-modal .code-modal-content pre .number { color: #f472b6; }

        .code-timer {
            text-align: center;
            margin-top: 1.2rem;
            color: #6c7fa0;
            font-size: 0.85rem;
        }

        .code-timer span {
            color: #a78bfa;
            font-weight: 600;
        }

        .footer-note {
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            margin-top: 2rem;
            padding-top: 1.8rem;
            border-top: 1px solid rgba(255,255,255,0.04);
            color: #6c7fa0;
            font-size: 0.9rem;
        }

        .footer-note .socials a {
            color: #6c7fa0;
            margin-left: 1.2rem;
            font-size: 1.3rem;
            transition: 0.25s;
        }

        .footer-note .socials a:hover {
            color: #b7aaff;
            transform: scale(1.1);
            display: inline-block;
        }

        @media (max-width: 900px) {
            .hero-card {
                padding: 2.5rem 1.8rem 2rem;
                border-radius: 2rem;
            }
            .name-title h1 {
                font-size: 3.2rem;
            }
            .contact-info {
                text-align: left;
                margin-top: 0.8rem;
                width: 100%;
                padding: 0.8rem 1.2rem;
            }
            .contact-info .phone {
                font-size: 1.3rem;
            }
            .header {
                flex-direction: column;
                padding-left: 0;
            }
            .projects-grid {
                grid-template-columns: 1fr;
            }
            .container {
                padding: 15px;
            }
            .about-section {
                padding: 1.2rem 1.5rem;
            }
            .code-modal .code-modal-content,
            .code-modal-project .code-modal-content {
                padding: 1.5rem;
                margin: 10px;
            }
            .code-modal .code-modal-content pre,
            .code-modal-project .code-modal-content pre {
                font-size: 0.7rem;
                padding: 1rem;
            }
            .experience-section,
            .reviews-section,
            .contact-form-section {
                padding: 1.8rem 1.5rem;
            }
            .experience-section .exp-content {
                padding: 1.5rem 1.5rem;
            }
            .menu-toggle {
                top: 20px;
                left: 20px;
                padding: 12px 14px;
                width: 48px;
            }
            .menu-toggle .bar {
                width: 24px;
            }
            .side-menu {
                width: 320px;
                padding: 80px 25px 30px;
            }
            .counter-section {
                grid-template-columns: repeat(2, 1fr);
                gap: 1rem;
            }
            .counter-item .counter-number {
                font-size: 2.2rem;
            }
        }

        @media (max-width: 600px) {
            .projects-grid {
                grid-template-columns: 1fr;
            }
            .name-title h1 {
                font-size: 2.6rem;
            }
            .hero-card {
                padding: 1.8rem 1.2rem 1.5rem;
                border-radius: 1.5rem;
            }
            .projects-header h2 {
                font-size: 1.4rem;
            }
            .footer-note {
                flex-direction: column;
                gap: 0.8rem;
                align-items: flex-start;
            }
            .footer-note .socials a {
                margin-left: 0;
                margin-right: 1.2rem;
            }
            .code-modal .code-modal-content,
            .code-modal-project .code-modal-content {
                padding: 1rem;
                border-radius: 1.2rem;
            }
            .code-modal .code-modal-content .modal-header h3,
            .code-modal-project .code-modal-content .modal-header h3 {
                font-size: 1rem;
            }
            .show-code-btn {
                padding: 12px 24px;
                font-size: 0.9rem;
                width: 100%;
                justify-content: center;
            }
            .projects-header {
                flex-direction: column;
                align-items: stretch;
            }
            .about-section p {
                font-size: 1rem;
            }
            .experience-section .exp-content p {
                font-size: 1rem;
            }
            .experience-section .exp-header h2,
            .reviews-section .reviews-header h2,
            .contact-form-section .form-header h2 {
                font-size: 1.8rem;
            }
            .menu-toggle {
                top: 15px;
                left: 15px;
                padding: 10px 12px;
                width: 44px;
            }
            .menu-toggle .bar {
                width: 22px;
                height: 2px;
            }
            .side-menu {
                width: 280px;
                padding: 70px 20px 25px;
            }
            .counter-section {
                grid-template-columns: 1fr 1fr;
                gap: 0.8rem;
                padding: 1rem;
            }
            .counter-item .counter-number {
                font-size: 1.8rem;
            }
            .reviews-grid {
                grid-template-columns: 1fr;
            }
            .contact-form-section {
                padding: 1.5rem 1.2rem;
            }
            .filter-buttons {
                justify-content: center;
            }
            .filter-btn {
                font-size: 0.75rem;
                padding: 6px 14px;
            }
            .project-item .show-code-btn-project {
                font-size: 0.7rem;
                padding: 6px 14px;
            }
        }
    </style>
</head>
<body>

    <div class="bg-wrapper">
        <div class="particles">
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
        </div>
    </div>

    <div class="menu-toggle" id="menuToggle" onclick="toggleMenu()">
        <span class="bar"></span>
        <span class="bar"></span>
        <span class="bar"></span>
    </div>

    <div class="side-menu" id="sideMenu">
        <div class="menu-profile">
            <div class="avatar">🚀</div>
            <div class="menu-name">Майк Ян</div>
            <div class="menu-age"><i class="fas fa-calendar-alt"></i> 14 лет · Full-stack разработчик</div>
        </div>

        <a class="menu-item" href="#" onclick="closeMenu()">
            <i class="fas fa-home"></i> Главная
        </a>
        <a class="menu-item" href="#projects" onclick="closeMenu()">
            <i class="fas fa-code"></i> Мои проекты
        </a>
        <a class="menu-item" href="#experience" onclick="closeMenu()">
            <i class="fas fa-star"></i> Мой опыт
        </a>
        <a class="menu-item" href="#reviews" onclick="closeMenu()">
            <i class="fas fa-comments"></i> Отзывы
        </a>
        <a class="menu-item" href="#contact" onclick="closeMenu()">
            <i class="fas fa-envelope"></i> Связаться
        </a>
        <a class="menu-item" href="#">
            <i class="fas fa-phone-alt"></i> Телефон
            <span class="menu-phone">8 928 166 3577</span>
        </a>

        <a class="menu-item experience-btn" href="#experience" onclick="closeMenu()">
            <i class="fas fa-chevron-down"></i> Мой Опыт
            <i class="fas fa-chevron-down"></i>
        </a>
    </div>

    <div class="overlay" id="overlay" onclick="toggleMenu()"></div>

    <div class="container">
        <div class="hero-card">

            <div class="header">
                <div class="name-title">
                    <h1>Майк Ян</h1>
                    <div class="badge">
                        <i class="fas fa-bolt"></i> Full-stack разработчик · 14 лет
                    </div>
                </div>
                <div class="contact-info">
                    <div class="phone">
                        <i class="fas fa-phone-alt"></i> 8 928 166 3577
                    </div>
                    <span class="label"><i class="far fa-clock"></i> Связь 24/7</span>
                </div>
            </div>

            <div class="about-section">
                <p>
                    <i class="fas fa-quote-left" style="color: #7c6df0; opacity: 0.5; margin-right: 8px;"></i>
                    Мне <span>14 лет</span>, и я создаю крутые сайты с душой. 
                    Мой первый проект — <span>«Ресторан в горах»</span> — уже получил 365 отзывов и оценку 9.8 из 10.
                    Второй проект — <span>«Тинькофф Вход»</span> — клон банковского входа с шифрованием паролей.
                    Каждый мой код — это <span>искусство</span> и <span>функциональность</span>.
                </p>
            </div>

            <div class="counter-section">
                <div class="counter-item">
                    <div class="counter-icon"><i class="fas fa-star"></i></div>
                    <div class="counter-number" id="counterReviews">0</div>
                    <div class="counter-label">Отзывов</div>
                </div>
                <div class="counter-item">
                    <div class="counter-icon"><i class="fas fa-code"></i></div>
                    <div class="counter-number" id="counterProjects">0</div>
                    <div class="counter-label">Проектов</div>
                </div>
                <div class="counter-item">
                    <div class="counter-icon"><i class="fas fa-calendar-alt"></i></div>
                    <div class="counter-number" id="counterAge">0</div>
                    <div class="counter-label">Лет</div>
                </div>
                <div class="counter-item">
                    <div class="counter-icon"><i class="fas fa-trophy"></i></div>
                    <div class="counter-number" id="counterExperience">0</div>
                    <div class="counter-label">Года опыта</div>
                </div>
            </div>

            <div class="projects-header" id="projects">
                <h2><i class="fas fa-code"></i> Мои проекты</h2>
            </div>

            <div class="filter-buttons">
                <button class="filter-btn active" data-filter="all" onclick="filterProjects('all')">Все</button>
                <button class="filter-btn" data-filter="web" onclick="filterProjects('web')">🌐 Веб-сайты</button>
                <button class="filter-btn" data-filter="app" onclick="filterProjects('app')">📱 Приложения</button>
                <button class="filter-btn" data-filter="bot" onclick="filterProjects('bot')">🤖 Боты</button>
            </div>

            <div class="projects-grid" id="projectsGrid">

                <!-- ПРОЕКТ 1: Ресторан в горах -->
                <div class="project-item" data-category="web">
                    <div class="project-img">
                        <img src="https://i.pinimg.com/originals/83/4a/1b/834a1b0a41c04703c0160321907f844f.jpg" alt="Ресторан в горах">
                    </div>
                    <span class="emoji">🏔️</span>
                    <h3>Ресторан в горах</h3>
                    <p>Сайт для ресторана с живым огнём, уютным залом и атмосферой гор. Рейтинг 9.8, 365 отзывов.</p>
                    <span class="tech"><i class="fas fa-tag"></i> Flask, HTML, CSS, JS</span>
                    <a href="#" class="project-link" onclick="alert('Этот проект в разработке. Скоро будет доступен!')">
                        Смотреть <i class="fas fa-arrow-right"></i>
                    </a>
                    <button class="show-code-btn-project" onclick="showProjectCode('restaurant')">
                        <i class="fas fa-code"></i> Показать код
                    </button>
                </div>

                <!-- ПРОЕКТ 2: Тинькофф Вход -->
                <div class="project-item" data-category="web">
                    <div class="project-img" style="background: #FFDD2D; display: flex; align-items: center; justify-content: center; font-size: 48px; font-weight: 800; color: #1a1a1a;">
                        Т
                    </div>
                    <span class="emoji">🏦</span>
                    <h3>Тинькофф Вход</h3>
                    <p>Клон страницы входа в Тинькофф с шифрованием паролей, регистрацией и личным кабинетом.</p>
                    <span class="tech"><i class="fas fa-tag"></i> Flask, SHA-256, Sessions</span>
                    <a href="/bank" class="project-link" target="_blank">
                        Открыть <i class="fas fa-arrow-right"></i>
                    </a>
                    <button class="show-code-btn-project" onclick="showProjectCode('tinkoff')">
                        <i class="fas fa-code"></i> Показать код
                    </button>
                </div>

                <!-- ПРОЕКТ 3: AI Чат-бот (демо) -->
                <div class="project-item" data-category="bot">
                    <span class="emoji">⚡</span>
                    <h3>AI Чат-бот</h3>
                    <p>Нейросеть для общения с памятью до 10k токенов. Распознаёт эмоции и контекст.</p>
                    <span class="tech"><i class="fas fa-tag"></i> Python, PyTorch, Flask</span>
                    <a href="#" class="project-link" onclick="alert('В разработке!')">
                        Смотреть <i class="fas fa-arrow-right"></i>
                    </a>
                </div>

                <!-- ПРОЕКТ 4: Доставка еды (демо) -->
                <div class="project-item" data-category="app">
                    <span class="emoji">📱</span>
                    <h3>Доставка еды</h3>
                    <p>Кроссплатформенное приложение для доставки еды с картой и отслеживанием заказов.</p>
                    <span class="tech"><i class="fas fa-tag"></i> Flutter, Firebase</span>
                    <a href="#" class="project-link" onclick="alert('В разработке!')">
                        Смотреть <i class="fas fa-arrow-right"></i>
                    </a>
                </div>

            </div>

            <div class="code-btn-wrapper">
                <button class="show-code-btn" onclick="showCode()">
                    <i class="fas fa-eye"></i> Показать код этого сайта
                </button>
            </div>

            <div class="experience-section" id="experience">
                <div class="exp-header">
                    <h2>✦ Мой Опыт ✦</h2>
                    <div class="exp-subtitle">Каждый день я становлюсь лучше</div>
                </div>

                <div class="exp-content">
                    <p>
                        <span class="highlight">Приветствую!</span> Меня зовут <span class="highlight">Майк Ян</span>, 
                        мне <span class="highlight-gold">14 лет</span>, и я уже 
                        <span class="highlight">2 года</span> занимаюсь программированием. 
                        Я учусь в школе программирования, где осваиваю современные технологии 
                        и создаю реальные проекты.
                    </p>
                    <p>
                        Каждый день я решаю новые задачи: от простых тренажёров до 
                        <span class="highlight">полноценных веб-приложений</span>. 
                        Моя главная страсть — <span class="highlight-gold">писать код</span>, 
                        который не только работает, но и <span class="highlight">вдохновляет</span>. 
                        Я люблю создавать сложные системы, разбираться в алгоритмах и 
                        находить <span class="highlight-gold">элегантные решения</span>.
                    </p>
                    <p>
                        Моя мечта — стать <span class="highlight">Full-stack разработчиком</span>, 
                        который создаёт продукты, меняющие мир. Я верю, что 
                        <span class="highlight-gold">качество</span> кода — это отражение 
                        качества мышления, и я стремлюсь к совершенству в каждой строке.
                    </p>
                    <p>
                        <span class="highlight">Сейчас</span> я активно изучаю 
                        <span class="highlight-gold">Flask</span>, работу с базами данных, 
                        создание адаптивных интерфейсов и развёртывание проектов на серверах. 
                        Мой девиз: <span class="highlight">«Код — это искусство»</span>.
                    </p>
                </div>

                <div class="exp-tags">
                    <span>🐍 Python</span>
                    <span>🌐 HTML/CSS</span>
                    <span>⚡ JavaScript</span>
                    <span>🔥 Flask</span>
                    <span>🗄️ SQL</span>
                    <span>🎨 UI/UX</span>
                    <span>🚀 Git</span>
                    <span>💡 Алгоритмы</span>
                </div>
            </div>

            <div class="reviews-section" id="reviews">
                <div class="reviews-header">
                    <h2>💬 Отзывы клиентов</h2>
                    <div class="reviews-subtitle">Что говорят обо мне мои клиенты</div>
                </div>

                <div class="reviews-grid">
                    <div class="review-item">
                        <div class="review-stars">★★★★★</div>
                        <div class="review-text">
                            "Майк создал потрясающий сайт для нашего ресторана! Всё сделано быстро, качественно и с душой. Клиенты в восторге от нового дизайна. Огромное спасибо!"
                        </div>
                        <div class="review-author">
                            <div class="author-avatar">А</div>
                            <div class="author-info">
                                <div class="author-name">Анна Петрова</div>
                                <div class="author-role">Владелец ресторана "Горная долина"</div>
                            </div>
                        </div>
                    </div>

                    <div class="review-item">
                        <div class="review-stars">★★★★★</div>
                        <div class="review-text">
                            "Невероятно талантливый молодой разработчик! Майк сделал для моего бизнеса Telegram-бота за 3 дня. Всё работает идеально, рекомендую всем!"
                        </div>
                        <div class="review-author">
                            <div class="author-avatar">С</div>
                            <div class="author-info">
                                <div class="author-name">Сергей Иванов</div>
                                <div class="author-role">Предприниматель</div>
                            </div>
                        </div>
                    </div>

                    <div class="review-item">
                        <div class="review-stars">★★★★★</div>
                        <div class="review-text">
                            "Майк — профессионал с большой буквы! Его подход к работе и внимание к деталям поражают. Сайт, который он сделал, превзошёл все мои ожидания!"
                        </div>
                        <div class="review-author">
                            <div class="author-avatar">Е</div>
                            <div class="author-info">
                                <div class="author-name">Екатерина Смирнова</div>
                                <div class="author-role">Дизайнер интерьеров</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="contact-form-section" id="contact">
                <div class="form-header">
                    <h2>📩 Свяжитесь со мной</h2>
                    <div class="form-subtitle">Оставьте заявку, и я отвечу в течение 24 часов</div>
                </div>

                <form class="contact-form" id="contactForm" onsubmit="submitForm(event)">
                    <div class="form-group">
                        <label><i class="fas fa-user"></i> Ваше имя</label>
                        <input type="text" id="formName" placeholder="Например: Александр" required>
                    </div>
                    <div class="form-group">
                        <label><i class="fas fa-envelope"></i> Ваш email</label>
                        <input type="email" id="formEmail" placeholder="example@mail.com" required>
                    </div>
                    <div class="form-group">
                        <label><i class="fas fa-comment"></i> Сообщение</label>
                        <textarea id="formMessage" placeholder="Расскажите о вашем проекте..." required></textarea>
                    </div>
                    <button type="submit" class="submit-btn" id="submitBtn">
                        <i class="fas fa-paper-plane"></i> Отправить заявку
                    </button>
                </form>

                <div class="form-success" id="formSuccess">
                    <i class="fas fa-check-circle"></i>
                    <p>Спасибо! Ваша заявка отправлена.<br>Я свяжусь с вами в ближайшее время! 🚀</p>
                </div>

                <div class="form-error" id="formError">
                    <i class="fas fa-exclamation-circle"></i>
                    <p>Ой! Что-то пошло не так.<br>Пожалуйста, попробуйте ещё раз или свяжитесь по телефону.</p>
                </div>
            </div>

            <div class="footer-note">
                <span>
                    <i class="far fa-copyright"></i> 2026 · Майк Ян · 14 лет · Код — это искусство
                </span>
                <div class="socials">
                    <a href="#"><i class="fab fa-github"></i></a>
                    <a href="#"><i class="fab fa-telegram"></i></a>
                    <a href="#"><i class="fab fa-linkedin-in"></i></a>
                    <a href="#"><i class="fab fa-whatsapp"></i></a>
                </div>
            </div>

        </div>
    </div>

    <!-- Модальное окно для кода проекта -->
    <div class="code-modal-project" id="codeModalProject">
        <div class="code-modal-content">
            <div class="modal-header">
                <h3><i class="fas fa-code"></i> <span id="projectCodeTitle">Код проекта</span></h3>
                <button class="modal-close" onclick="closeProjectCode()"><i class="fas fa-times"></i></button>
            </div>
            <pre id="projectCodeDisplay"><span class="comment">Загрузка кода...</span></pre>
            <div class="code-timer-project">
                <i class="fas fa-clock"></i> Окно закроется автоматически через <span id="timerProjectCount">10</span> секунд
            </div>
        </div>
    </div>

    <!-- Модальное окно с кодом сайта -->
    <div class="code-modal" id="codeModal">
        <div class="code-modal-content">
            <div class="modal-header">
                <h3><i class="fas fa-code"></i> Исходный код сайта</h3>
                <button class="modal-close" onclick="closeCode()"><i class="fas fa-times"></i></button>
            </div>
            <pre id="codeDisplay">
<span class="comment"># ============================================</span>
<span class="comment">#  ПОРТФОЛИО МАЙК ЯН — ВЕСЬ КОД В ОДНОМ ФАЙЛЕ</span>
<span class="comment"># ============================================</span>

<span class="keyword">from</span> flask <span class="keyword">import</span> Flask, render_template_string, request, jsonify
<span class="keyword">import</span> smtplib
<span class="keyword">from</span> email.mime.text <span class="keyword">import</span> MIMEText
<span class="keyword">from</span> email.mime.multipart <span class="keyword">import</span> MIMEMultipart

app = Flask(__name__)

<span class="comment"># Настройки почты</span>
EMAIL_SENDER = <span class="string">"mike228564@gmail.com"</span>
EMAIL_PASSWORD = <span class="string">"awxo uobw bvwx xvls"</span>
EMAIL_RECEIVER = <span class="string">"mike228564@gmail.com"</span>

<span class="function">@app.route</span>(<span class="string">'/'</span>)
<span class="keyword">def</span> <span class="function">portfolio</span>():
    <span class="keyword">return</span> render_template_string(HTML_TEMPLATE)

<span class="function">@app.route</span>(<span class="string">'/send'</span>, methods=[<span class="string">'POST'</span>])
<span class="keyword">def</span> <span class="function">send</span>():
    <span class="comment"># Отправка писем</span>
    <span class="keyword">pass</span>

<span class="keyword">if</span> __name__ == <span class="string">'__main__'</span>:
    app.run(debug=<span class="keyword">True</span>, host=<span class="string">'0.0.0.0'</span>, port=<span class="number">5000</span>)
            </pre>
            <div class="code-timer">
                <i class="fas fa-clock"></i> Окно закроется автоматически через <span id="timerCount">5</span> секунд
            </div>
        </div>
    </div>

    <script>
        // ======= МЕНЮ =======
        function toggleMenu() {
            const menu = document.getElementById('sideMenu');
            const toggle = document.getElementById('menuToggle');
            const overlay = document.getElementById('overlay');
            const isOpen = menu.classList.contains('open');

            menu.classList.toggle('open');
            toggle.classList.toggle('active');
            overlay.classList.toggle('active');

            document.body.style.overflow = isOpen ? '' : 'hidden';
        }

        function closeMenu() {
            const menu = document.getElementById('sideMenu');
            const toggle = document.getElementById('menuToggle');
            const overlay = document.getElementById('overlay');

            menu.classList.remove('open');
            toggle.classList.remove('active');
            overlay.classList.remove('active');
            document.body.style.overflow = '';
        }

        document.addEventListener('keydown', function(e) {
            if (e.key === 'Escape') {
                const menu = document.getElementById('sideMenu');
                if (menu.classList.contains('open')) {
                    toggleMenu();
                }
                closeCode();
                closeProjectCode();
            }
        });

        // ======= КОД САЙТА =======
        let timerInterval = null;
        let timerValue = 5;
        let codeShown = false;

        function showCode() {
            if (codeShown) return;
            codeShown = true;

            const modal = document.getElementById('codeModal');
            modal.classList.add('active');
            document.body.style.overflow = 'hidden';

            timerValue = 5;
            document.getElementById('timerCount').textContent = timerValue;

            if (timerInterval) clearInterval(timerInterval);
            timerInterval = setInterval(() => {
                timerValue--;
                document.getElementById('timerCount').textContent = timerValue;
                if (timerValue <= 0) {
                    clearInterval(timerInterval);
                    closeCode();
                }
            }, 1000);

            const btn = document.querySelector('.show-code-btn');
            btn.style.display = 'none';
        }

        function closeCode() {
            const modal = document.getElementById('codeModal');
            modal.classList.remove('active');
            document.body.style.overflow = '';
            if (timerInterval) {
                clearInterval(timerInterval);
                timerInterval = null;
            }
        }

        document.getElementById('codeModal').addEventListener('click', function(e) {
            if (e.target === this) {
                closeCode();
            }
        });

        // ======= КОД ПРОЕКТОВ =======
        let timerProjectInterval = null;
        let timerProjectValue = 10;

        // Код для ресторана
        const RESTAURANT_CODE = `from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = \"\"\"
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ресторан в горах</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=Playfair+Display:ital,wght@0,500;0,700;1,500&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
    <style>
        /* Все стили ресторана... */
        body {
            background: #0f0d0b;
            color: #e8e0d7;
            font-family: 'Inter', sans-serif;
        }
        /* ... полный код проекта ... */
    </style>
</head>
<body>
    <div class="container">
        <h1>Ресторан в горах</h1>
        <p>Живописная природа, блюда на живом огне, уютная атмосфера</p>
        <p>⭐ 9.8/10 · 365 отзывов</p>
        <p>📞 8 928 166 3577</p>
    </div>
</body>
</html>
\"\"\"

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)`;

        // Код для Тинькофф
        const TINKOFF_CODE = `from flask import Flask, render_template_string, request, redirect, session, flash
import hashlib
import re

app = Flask(__name__)
app.secret_key = 'your-secret-key'

# База данных
users_db = {
    'user@example.com': {
        'password_hash': hashlib.sha256('password123'.encode()).hexdigest(),
        'name': 'Иван Иванов',
        'phone': '+7 (999) 123-45-67'
    }
}

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

@app.route('/')
def index():
    if 'user' in session:
        return redirect('/dashboard')
    return render_template_string(LOGIN_TEMPLATE)

@app.route('/login', methods=['POST'])
def login():
    login_input = request.form.get('login')
    password = request.form.get('password')
    # ... полная логика входа ...
    return redirect('/')

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/')
    return render_template_string(DASHBOARD_TEMPLATE, user=session['user'])

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)`;

        function showProjectCode(project) {
            const modal = document.getElementById('codeModalProject');
            const display = document.getElementById('projectCodeDisplay');
            const title = document.getElementById('projectCodeTitle');

            if (project === 'restaurant') {
                title.textContent = 'Код проекта: Ресторан в горах';
                display.textContent = RESTAURANT_CODE;
            } else if (project === 'tinkoff') {
                title.textContent = 'Код проекта: Тинькофф Вход';
                display.textContent = TINKOFF_CODE;
            }

            modal.classList.add('active');
            document.body.style.overflow = 'hidden';

            timerProjectValue = 10;
            document.getElementById('timerProjectCount').textContent = timerProjectValue;

            if (timerProjectInterval) clearInterval(timerProjectInterval);
            timerProjectInterval = setInterval(() => {
                timerProjectValue--;
                document.getElementById('timerProjectCount').textContent = timerProjectValue;
                if (timerProjectValue <= 0) {
                    clearInterval(timerProjectInterval);
                    closeProjectCode();
                }
            }, 1000);
        }

        function closeProjectCode() {
            const modal = document.getElementById('codeModalProject');
            modal.classList.remove('active');
            document.body.style.overflow = '';
            if (timerProjectInterval) {
                clearInterval(timerProjectInterval);
                timerProjectInterval = null;
            }
        }

        document.getElementById('codeModalProject').addEventListener('click', function(e) {
            if (e.target === this) {
                closeProjectCode();
            }
        });

        // ======= СЧЁТЧИКИ =======
        function animateCounter(element, target, suffix = '') {
            let current = 0;
            const increment = Math.ceil(target / 50);
            const interval = setInterval(() => {
                current += increment;
                if (current >= target) {
                    current = target;
                    clearInterval(interval);
                }
                element.textContent = current + suffix;
            }, 40);
        }

        window.addEventListener('load', function() {
            animateCounter(document.getElementById('counterReviews'), 365);
            animateCounter(document.getElementById('counterProjects'), 4);
            animateCounter(document.getElementById('counterAge'), 14);
            animateCounter(document.getElementById('counterExperience'), 2);
        });

        // ======= ФИЛЬТРАЦИЯ =======
        function filterProjects(category) {
            const projects = document.querySelectorAll('.project-item');
            const buttons = document.querySelectorAll('.filter-btn');

            buttons.forEach(btn => {
                btn.classList.remove('active');
                if (btn.dataset.filter === category) {
                    btn.classList.add('active');
                }
            });

            projects.forEach(project => {
                const projectCategory = project.dataset.category;
                if (category === 'all' || projectCategory === category) {
                    project.classList.remove('hidden');
                    project.style.display = 'flex';
                } else {
                    project.classList.add('hidden');
                    project.style.display = 'none';
                }
            });
        }

        // ======= ОТПРАВКА ФОРМЫ =======
        function submitForm(event) {
            event.preventDefault();

            const submitBtn = document.getElementById('submitBtn');
            const form = document.getElementById('contactForm');
            const success = document.getElementById('formSuccess');
            const error = document.getElementById('formError');

            submitBtn.disabled = true;
            submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Отправка...';

            success.classList.remove('show');
            error.classList.remove('show');

            const name = document.getElementById('formName').value;
            const email = document.getElementById('formEmail').value;
            const message = document.getElementById('formMessage').value;

            fetch('/send', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: `name=${encodeURIComponent(name)}&email=${encodeURIComponent(email)}&message=${encodeURIComponent(message)}`
            })
            .then(response => response.json())
            .then(data => {
                if (data.status === 'success') {
                    form.style.display = 'none';
                    success.classList.add('show');
                } else {
                    error.classList.add('show');
                }
                submitBtn.disabled = false;
                submitBtn.innerHTML = '<i class="fas fa-paper-plane"></i> Отправить заявку';
            })
            .catch(() => {
                error.classList.add('show');
                submitBtn.disabled = false;
                submitBtn.innerHTML = '<i class="fas fa-paper-plane"></i> Отправить заявку';
            });
        }

        // ======= ПРОКРУТКА =======
        document.querySelectorAll('a[href="#experience"]').forEach(link => {
            link.addEventListener('click', function(e) {
                e.preventDefault();
                const target = document.getElementById('experience');
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
                closeMenu();
            });
        });
    </script>

</body>
</html>
'''


@app.route('/')
def portfolio():
    return render_template_string(HTML_TEMPLATE)


@app.route('/send', methods=['POST'])
def send_email_route():
    """Обработчик отправки формы"""
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')

    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_SENDER
        msg['To'] = EMAIL_RECEIVER
        msg['Subject'] = f"Новая заявка с портфолио от {name}"

        body = f"""
        📩 НОВАЯ ЗАЯВКА С ПОРТФОЛИО

        👤 Имя: {name}
        📧 Email: {email}
        💬 Сообщение:
        {message}

        --------------------------------
        Отправлено с сайта-портфолио Майк Ян
        """

        msg.attach(MIMEText(body, 'plain', 'utf-8'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()

        return {"status": "success"}
    except Exception as e:
        print(f"Ошибка отправки: {e}")
        return {"status": "error", "message": str(e)}


# ============================================
# ВТОРОЙ ПРОЕКТ: ТИНЬКОФФ ВХОД
# ============================================
import hashlib
import re

app.secret_key = 'your-secret-key-change-in-production'

# База данных пользователей
users_db = {
    'user@example.com': {
        'password_hash': hashlib.sha256('password123'.encode()).hexdigest(),
        'name': 'Иван Иванов',
        'phone': '+7 (999) 123-45-67'
    },
    'test@tinkoff.ru': {
        'password_hash': hashlib.sha256('test123'.encode()).hexdigest(),
        'name': 'Тестовый Пользователь',
        'phone': '+7 (999) 987-65-43'
    }
}


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_phone(phone):
    pattern = r'^\+7 \(\d{3}\) \d{3}-\d{2}-\d{2}$'
    return re.match(pattern, phone) is not None


# Шаблоны для банковского проекта
LOGIN_TEMPLATE = '''
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Вход в Тинькофф</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        .container {
            width: 100%;
            max-width: 440px;
        }
        .login-card {
            background: white;
            border-radius: 24px;
            padding: 48px 40px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.15);
            transition: transform 0.3s ease;
        }
        .login-card:hover {
            transform: translateY(-5px);
        }
        .logo {
            text-align: center;
            margin-bottom: 32px;
        }
        .logo svg {
            max-width: 160px;
        }
        h1 {
            font-size: 28px;
            font-weight: 700;
            color: #1a1a1a;
            margin-bottom: 8px;
            text-align: center;
        }
        .subtitle {
            text-align: center;
            color: #666;
            font-size: 16px;
            margin-bottom: 32px;
        }
        .form-group {
            margin-bottom: 24px;
        }
        label {
            display: block;
            font-size: 14px;
            font-weight: 600;
            color: #333;
            margin-bottom: 8px;
        }
        input {
            width: 100%;
            padding: 14px 16px;
            border: 2px solid #e1e5ea;
            border-radius: 12px;
            font-size: 16px;
            transition: all 0.3s ease;
            background: #fafbfc;
        }
        input:focus {
            outline: none;
            border-color: #FFDD2D;
            box-shadow: 0 0 0 4px rgba(255, 221, 45, 0.2);
            background: white;
        }
        .password-wrapper {
            position: relative;
        }
        .toggle-password {
            position: absolute;
            right: 12px;
            top: 50%;
            transform: translateY(-50%);
            background: none;
            border: none;
            font-size: 20px;
            cursor: pointer;
            padding: 5px;
        }
        .btn-login {
            width: 100%;
            padding: 16px;
            background: #FFDD2D;
            color: #1a1a1a;
            border: none;
            border-radius: 12px;
            font-size: 18px;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.3s ease;
            margin-top: 8px;
        }
        .btn-login:hover {
            background: #f5d020;
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(255, 221, 45, 0.3);
        }
        .btn-login:active {
            transform: translateY(0);
        }
        .extra-links {
            display: flex;
            justify-content: center;
            gap: 12px;
            margin-top: 24px;
            font-size: 14px;
        }
        .extra-links a {
            color: #1a1a1a;
            text-decoration: none;
            font-weight: 500;
            transition: color 0.3s ease;
        }
        .extra-links a:hover {
            color: #FFDD2D;
        }
        .alert {
            padding: 12px 16px;
            border-radius: 12px;
            margin-bottom: 20px;
            font-size: 14px;
            font-weight: 500;
        }
        .alert-success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        .alert-error {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
        @media (max-width: 480px) {
            .login-card {
                padding: 32px 20px;
            }
            h1 {
                font-size: 24px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="login-card">
            <div class="logo">
                <svg viewBox="0 0 160 50" fill="none">
                    <rect width="160" height="50" rx="10" fill="#FFDD2D"/>
                    <text x="20" y="33" font-family="Arial, sans-serif" font-weight="800" font-size="22" fill="#1A1A1A">Тинькофф</text>
                </svg>
            </div>

            <h1>Вход в аккаунт</h1>
            <p class="subtitle">Войдите, чтобы управлять своими финансами</p>

            {% with messages = get_flashed_messages(with_categories=true) %}
                {% if messages %}
                    {% for category, message in messages %}
                        <div class="alert alert-{{ category }}">{{ message }}</div>
                    {% endfor %}
                {% endif %}
            {% endwith %}

            <form action="/bank/login" method="POST">
                <div class="form-group">
                    <label for="login">Email или номер телефона</label>
                    <input type="text" id="login" name="login" placeholder="example@mail.com или +7 (999) 123-45-67" required>
                </div>

                <div class="form-group">
                    <label for="password">Пароль</label>
                    <div class="password-wrapper">
                        <input type="password" id="password" name="password" placeholder="Введите пароль" required>
                        <button type="button" class="toggle-password" onclick="togglePassword()">👁️</button>
                    </div>
                </div>

                <button type="submit" class="btn-login">Войти</button>
            </form>

            <div class="extra-links">
                <a href="#">Забыли пароль?</a>
                <span>|</span>
                <a href="/bank/register">Регистрация</a>
            </div>
        </div>
    </div>

    <script>
        function togglePassword() {
            const passwordInput = document.getElementById('password');
            const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
            passwordInput.setAttribute('type', type);
        }
    </script>
</body>
</html>
'''

DASHBOARD_TEMPLATE = '''
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Личный кабинет - Тинькофф</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: #f5f7fa;
            min-height: 100vh;
        }
        .header {
            background: white;
            box-shadow: 0 2px 10px rgba(0,0,0,0.08);
            padding: 16px 40px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .header-logo svg {
            height: 36px;
        }
        .header-user {
            display: flex;
            align-items: center;
            gap: 16px;
        }
        .user-avatar {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            background: #FFDD2D;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            font-size: 18px;
            color: #1a1a1a;
        }
        .btn-logout {
            padding: 8px 20px;
            background: #f0f0f0;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600;
            transition: background 0.3s ease;
        }
        .btn-logout:hover {
            background: #e0e0e0;
        }
        .container {
            max-width: 1200px;
            margin: 40px auto;
            padding: 0 20px;
        }
        .welcome-card {
            background: white;
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.06);
            margin-bottom: 30px;
        }
        .welcome-card h1 {
            font-size: 32px;
            color: #1a1a1a;
            margin-bottom: 8px;
        }
        .welcome-card p {
            color: #666;
            font-size: 16px;
        }
        .cards-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 24px;
            margin-top: 30px;
        }
        .card-item {
            background: white;
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.05);
            transition: transform 0.3s ease;
        }
        .card-item:hover {
            transform: translateY(-4px);
        }
        .card-item h3 {
            font-size: 14px;
            color: #888;
            margin-bottom: 8px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .card-item .value {
            font-size: 24px;
            font-weight: 700;
            color: #1a1a1a;
        }
        .info-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 16px;
            margin-top: 20px;
        }
        .info-item {
            padding: 12px 0;
            border-bottom: 1px solid #f0f0f0;
        }
        .info-item label {
            font-size: 12px;
            color: #888;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .info-item .value {
            font-size: 16px;
            font-weight: 500;
            color: #1a1a1a;
            margin-top: 4px;
        }
        .alert {
            padding: 12px 16px;
            border-radius: 12px;
            margin-bottom: 20px;
            font-size: 14px;
            font-weight: 500;
        }
        .alert-success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        @media (max-width: 640px) {
            .header {
                padding: 12px 16px;
                flex-direction: column;
                gap: 12px;
            }
            .info-grid {
                grid-template-columns: 1fr;
            }
            .welcome-card {
                padding: 24px;
            }
        }
    </style>
</head>
<body>
    <header class="header">
        <div class="header-logo">
            <svg viewBox="0 0 160 50" height="36">
                <rect width="160" height="50" rx="10" fill="#FFDD2D"/>
                <text x="20" y="33" font-family="Arial, sans-serif" font-weight="800" font-size="22" fill="#1A1A1A">Тинькофф</text>
            </svg>
        </div>
        <div class="header-user">
            <span style="font-weight: 500;">{{ user.name }}</span>
            <div class="user-avatar">{{ user.name[0] }}</div>
            <a href="/bank/logout" class="btn-logout">Выйти</a>
        </div>
    </header>

    <div class="container">
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="alert alert-{{ category }}">{{ message }}</div>
                {% endfor %}
            {% endif %}
        {% endwith %}

        <div class="welcome-card">
            <h1>Добро пожаловать, {{ user.name }}! 👋</h1>
            <p>Рады видеть вас в вашем личном кабинете Тинькофф</p>

            <div class="info-grid">
                <div class="info-item">
                    <label>Email</label>
                    <div class="value">{{ user.email }}</div>
                </div>
                <div class="info-item">
                    <label>Телефон</label>
                    <div class="value">{{ user.phone }}</div>
                </div>
            </div>
        </div>

        <div class="cards-grid">
            <div class="card-item">
                <h3>Баланс</h3>
                <div class="value">1 234 567 ₽</div>
            </div>
            <div class="card-item">
                <h3>Кешбэк</h3>
                <div class="value">3 456 ₽</div>
            </div>
            <div class="card-item">
                <h3>Бонусы</h3>
                <div class="value">1 234</div>
            </div>
            <div class="card-item">
                <h3>Статус</h3>
                <div class="value">Premium</div>
            </div>
        </div>
    </div>
</body>
</html>
'''

REGISTER_TEMPLATE = '''
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Регистрация - Тинькофф</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        .container {
            width: 100%;
            max-width: 440px;
        }
        .register-card {
            background: white;
            border-radius: 24px;
            padding: 40px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.15);
        }
        .logo {
            text-align: center;
            margin-bottom: 24px;
        }
        .logo svg {
            max-width: 160px;
        }
        h1 {
            font-size: 24px;
            font-weight: 700;
            color: #1a1a1a;
            margin-bottom: 8px;
            text-align: center;
        }
        .subtitle {
            text-align: center;
            color: #666;
            font-size: 14px;
            margin-bottom: 24px;
        }
        .form-group {
            margin-bottom: 16px;
        }
        label {
            display: block;
            font-size: 13px;
            font-weight: 600;
            color: #333;
            margin-bottom: 6px;
        }
        input {
            width: 100%;
            padding: 12px 14px;
            border: 2px solid #e1e5ea;
            border-radius: 10px;
            font-size: 15px;
            transition: all 0.3s ease;
            background: #fafbfc;
        }
        input:focus {
            outline: none;
            border-color: #FFDD2D;
            box-shadow: 0 0 0 4px rgba(255, 221, 45, 0.2);
            background: white;
        }
        .btn-register {
            width: 100%;
            padding: 14px;
            background: #FFDD2D;
            color: #1a1a1a;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.3s ease;
            margin-top: 8px;
        }
        .btn-register:hover {
            background: #f5d020;
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(255, 221, 45, 0.3);
        }
        .extra-links {
            text-align: center;
            margin-top: 16px;
            font-size: 14px;
        }
        .extra-links a {
            color: #1a1a1a;
            text-decoration: none;
            font-weight: 500;
            transition: color 0.3s ease;
        }
        .extra-links a:hover {
            color: #FFDD2D;
        }
        .alert {
            padding: 10px 14px;
            border-radius: 10px;
            margin-bottom: 16px;
            font-size: 13px;
            font-weight: 500;
        }
        .alert-success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        .alert-error {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
        @media (max-width: 480px) {
            .register-card {
                padding: 24px 16px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="register-card">
            <div class="logo">
                <svg viewBox="0 0 160 50" fill="none">
                    <rect width="160" height="50" rx="10" fill="#FFDD2D"/>
                    <text x="20" y="33" font-family="Arial, sans-serif" font-weight="800" font-size="22" fill="#1A1A1A">Тинькофф</text>
                </svg>
            </div>

            <h1>Создайте аккаунт</h1>
            <p class="subtitle">Зарегистрируйтесь, чтобы начать пользоваться сервисом</p>

            {% with messages = get_flashed_messages(with_categories=true) %}
                {% if messages %}
                    {% for category, message in messages %}
                        <div class="alert alert-{{ category }}">{{ message }}</div>
                    {% endfor %}
                {% endif %}
            {% endwith %}

            <form action="/bank/register" method="POST">
                <div class="form-group">
                    <label for="email">Email</label>
                    <input type="email" id="email" name="email" placeholder="example@mail.com" required>
                </div>

                <div class="form-group">
                    <label for="phone">Номер телефона</label>
                    <input type="text" id="phone" name="phone" placeholder="+7 (999) 123-45-67" required>
                </div>

                <div class="form-group">
                    <label for="name">Имя</label>
                    <input type="text" id="name" name="name" placeholder="Иван Иванов" required>
                </div>

                <div class="form-group">
                    <label for="password">Пароль</label>
                    <input type="password" id="password" name="password" placeholder="Минимум 6 символов" required>
                </div>

                <div class="form-group">
                    <label for="confirm_password">Подтвердите пароль</label>
                    <input type="password" id="confirm_password" name="confirm_password" placeholder="Введите пароль еще раз" required>
                </div>

                <button type="submit" class="btn-register">Зарегистрироваться</button>
            </form>

            <div class="extra-links">
                Уже есть аккаунт? <a href="/bank">Войти</a>
            </div>
        </div>
    </div>
</body>
</html>
'''


# Маршруты для банковского проекта
@app.route('/bank')
def bank_index():
    from flask import session as flask_session
    if 'user' in flask_session:
        return redirect('/bank/dashboard')
    return render_template_string(LOGIN_TEMPLATE)


@app.route('/bank/login', methods=['POST'])
def bank_login():
    from flask import session as flask_session, flash, redirect
    login_input = request.form.get('login')
    password = request.form.get('password')

    if not login_input or not password:
        flash('Пожалуйста, заполните все поля', 'error')
        return redirect('/bank')

    is_email = validate_email(login_input)
    is_phone = validate_phone(login_input)

    if not is_email and not is_phone:
        flash('Введите корректный email или номер телефона', 'error')
        return redirect('/bank')

    user_found = None
    for email, data in users_db.items():
        if email == login_input or data.get('phone') == login_input:
            user_found = (email, data)
            break

    if user_found:
        email, user_data = user_found
        if user_data['password_hash'] == hash_password(password):
            flask_session['user'] = {
                'email': email,
                'name': user_data['name'],
                'phone': user_data['phone']
            }
            flash('Вход выполнен успешно!', 'success')
            return redirect('/bank/dashboard')
        else:
            flash('Неверный пароль', 'error')
    else:
        flash('Пользователь не найден', 'error')

    return redirect('/bank')


@app.route('/bank/dashboard')
def bank_dashboard():
    from flask import session as flask_session, flash, redirect
    if 'user' not in flask_session:
        flash('Пожалуйста, войдите в систему', 'error')
        return redirect('/bank')
    return render_template_string(DASHBOARD_TEMPLATE, user=flask_session['user'])


@app.route('/bank/logout')
def bank_logout():
    from flask import session as flask_session, flash, redirect
    flask_session.pop('user', None)
    flash('Вы вышли из системы', 'success')
    return redirect('/bank')


@app.route('/bank/register', methods=['GET', 'POST'])
def bank_register():
    from flask import session as flask_session, flash, redirect
    if request.method == 'POST':
        email = request.form.get('email')
        phone = request.form.get('phone')
        name = request.form.get('name')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if not all([email, phone, name, password, confirm_password]):
            flash('Заполните все поля', 'error')
            return render_template_string(REGISTER_TEMPLATE)

        if not validate_email(email):
            flash('Некорректный email', 'error')
            return render_template_string(REGISTER_TEMPLATE)

        if not validate_phone(phone):
            flash('Некорректный номер телефона (формат: +7 (999) 123-45-67)', 'error')
            return render_template_string(REGISTER_TEMPLATE)

        if password != confirm_password:
            flash('Пароли не совпадают', 'error')
            return render_template_string(REGISTER_TEMPLATE)

        if len(password) < 6:
            flash('Пароль должен содержать минимум 6 символов', 'error')
            return render_template_string(REGISTER_TEMPLATE)

        if email in users_db:
            flash('Пользователь с таким email уже существует', 'error')
            return render_template_string(REGISTER_TEMPLATE)

        users_db[email] = {
            'password_hash': hash_password(password),
            'name': name,
            'phone': phone
        }

        flash('Регистрация успешна! Теперь войдите в систему', 'success')
        return redirect('/bank')

    return render_template_string(REGISTER_TEMPLATE)


if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🚀 СЕРВЕР ЗАПУЩЕН!")
    print("📱 Откройте в браузере: http://127.0.0.1:5000")
    print("")
    print("🏔️  Проект 1: Ресторан в горах")
    print("🏦  Проект 2: Тинькофф Вход — http://127.0.0.1:5000/bank")
    print("   📧 Тестовые данные для входа:")
    print("   Email: user@example.com")
    print("   Пароль: password123")
    print("=" * 60 + "\n")
    app.run(debug=True, host='0.0.0.0', port=5000)