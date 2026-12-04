
<template>
 <nav>
        <div class="logo">
            SHAMA
        </div>

        <div class="nav-links">
            <RouterLink to="#home">Home</RouterLink>
            <RouterLink to="#features">Features</RouterLink>
            <RouterLink to="#about">About</RouterLink>
        </div>

        <div class="nav-buttons">
            <RouterLink to="/login" class="btn login">Login</RouterLink>
            <RouterLink to="/register" class="btn register">Register</RouterLink>
        </div>
    </nav>

    <!-- HERO -->

    <main class="hero" id="home">

        <section class="hero-content">

            <div class="eyebrow">
                <span></span>
                A BETTER WAY TO CONNECT
            </div>

            <h1>
                Stay close.<br>
                <span class="muted">Even miles</span><br>
                apart.
            </h1>

            <p class="description">
                Conversations make connections stronger.
                Send messages, make calls and share moments
                with the people who matter — all in one place.
            </p>

            <div class="hero-actions">
                <RouterLink to="/register" class="primary-btn">
                    Get started
                </RouterLink>

                <RouterLink to="#features" class="secondary-btn">
                    Discover SHAMA <span>→</span>
                </RouterLink>
            </div>

        </section>

        <!-- CHAT PREVIEW -->

        <section class="hero-visual">

            <div class="chat-card">

                <div class="chat-header">

                    <div class="chat-person">

                        <div class="avatar">A</div>

                        <div class="person-info">
                            <h3>Alex Morgan</h3>
                            <p>
                                <span class="online"></span>
                                Online now
                            </p>
                        </div>

                    </div>

                    <div class="call-symbol">☎</div>

                </div>

                <div class="chat-body">

                    <p class="date">TODAY · 10:42 AM</p>

                    <div class="message received">
                        Hey! It's been a while.
                        How have you been?
                    </div>

                    <div class="message sent">
                        Doing great! We should catch up soon.
                    </div>

                    <div class="message received">
                        Absolutely! Let's have a call this evening.
                    </div>

                    <div class="message sent">
                        Sounds like a plan!
                        <div class="message-time">10:45 AM · ✓✓</div>
                    </div>

                </div>

                <div class="chat-footer">
                    <p>Write a message...</p>
                    <div class="send-btn">↑</div>
                </div>

            </div>

            <div class="floating-label">
                <p>THE POWER OF CONNECTION</p>
                <h4>One conversation can change everything.</h4>
            </div>

        </section>

    </main>

    <!-- FEATURES -->

    <section class="features" id="features">

        <div class="feature">
            <h3>Meaningful Messages</h3>
            <p>
                Share your thoughts instantly.
                Keep every conversation flowing.
            </p>
        </div>

        <div class="feature">
            <h3>Voice & Video Calls</h3>
            <p>
                Hear the voices and see the faces
                that make every connection special.
            </p>
        </div>

        <div class="feature">
            <h3>Closer Connections</h3>
            <p>
                Stay connected with your friends,
                family and people who matter.
            </p>
        </div>

    </section>

    <!-- FOOTER -->

    <footer id="about">
        <p>© 2026 SHAMA. All rights reserved.</p>
        <p>Every Voice, Connected.</p>
    </footer>






</template>

<style scoped>
 @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'DM Sans', sans-serif;
            background: #f7f7f5;
            color: #171717;
        }

        /* NAVBAR */

        nav {
            max-width: 1280px;
            margin: auto;
            padding: 28px 50px;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }

        .logo {
            font-family: 'Manrope', sans-serif;
            font-size: 29px;
            font-weight: 800;
            letter-spacing: -2px;
        }

        .logo span {
            font-size: 11px;
            letter-spacing: 2px;
            margin-left: 5px;
            color: #777;
            font-weight: 600;
        }

        .nav-links {
            display: flex;
            gap: 35px;
        }

        .nav-links a {
            text-decoration: none;
            color: #666;
            font-size: 14px;
            transition: 0.3s;
        }

        .nav-links a:hover {
            color: #000;
        }

        .nav-buttons {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .btn {
            text-decoration: none;
            padding: 12px 23px;
            border-radius: 30px;
            font-size: 13px;
            font-weight: 600;
            transition: 0.3s;
        }

        .login {
            color: #222;
            border: 1px solid #dededb;
        }

        .login:hover {
            background: #ededeb;
        }

        .register {
            background: #171717;
            color: white;
        }

        .register:hover {
            background: #444;
            transform: translateY(-2px);
        }

        /* HERO SECTION */

        .hero {
            max-width: 1280px;
            min-height: 650px;
            margin: auto;
            padding: 90px 50px 100px;
            display: grid;
            grid-template-columns: 1fr 0.9fr;
            align-items: center;
            gap: 70px;
        }

        .hero-content {
            max-width: 570px;
        }

        .eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 10px;
            border: 1px solid #dededb;
            padding: 9px 16px;
            border-radius: 30px;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 1px;
            color: #555;
            margin-bottom: 30px;
        }

        .eyebrow span {
            width: 7px;
            height: 7px;
            background: #222;
            border-radius: 50%;
        }

        h1 {
            font-family: 'Manrope', sans-serif;
            font-size: clamp(48px, 6vw, 76px);
            line-height: 1.08;
            letter-spacing: -4px;
            font-weight: 800;
            margin-bottom: 25px;
        }

        h1 .muted {
            color: #999;
        }

        .description {
            max-width: 440px;
            color: #777;
            font-size: 16px;
            line-height: 1.9;
            margin-bottom: 35px;
        }

        .hero-actions {
            display: flex;
            gap: 14px;
            align-items: center;
        }

        .primary-btn {
            display: inline-block;
            text-decoration: none;
            background: #171717;
            color: white;
            padding: 16px 28px;
            border-radius: 30px;
            font-size: 14px;
            font-weight: 600;
            transition: 0.3s;
        }

        .primary-btn:hover {
            background: #444;
            transform: translateY(-3px);
        }

        .secondary-btn {
            display: inline-block;
            text-decoration: none;
            color: #333;
            padding: 16px 22px;
            font-size: 14px;
            font-weight: 600;
        }

        .secondary-btn span {
            margin-left: 7px;
        }

        /* CHAT PREVIEW */

        .hero-visual {
            display: flex;
            justify-content: center;
            position: relative;
        }

        .chat-card {
            width: 390px;
            background: white;
            border: 1px solid #e9e9e6;
            border-radius: 27px;
            padding: 25px;
            box-shadow: 0 25px 70px rgba(0,0,0,0.06);
            position: relative;
            z-index: 2;
        }

        .chat-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding-bottom: 20px;
            border-bottom: 1px solid #eeeeeb;
        }

        .chat-person {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .avatar {
            width: 43px;
            height: 43px;
            border-radius: 50%;
            background: #e8e8e5;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 15px;
            font-weight: 700;
        }

        .person-info h3 {
            font-size: 14px;
            margin-bottom: 4px;
        }

        .person-info p {
            font-size: 11px;
            color: #888;
        }

        .online {
            width: 8px;
            height: 8px;
            background: #333;
            border-radius: 50%;
            display: inline-block;
            margin-right: 4px;
        }

        .call-symbol {
            width: 37px;
            height: 37px;
            background: #171717;
            color: white;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 17px;
        }

        .chat-body {
            padding: 28px 0;
        }

        .date {
            text-align: center;
            font-size: 10px;
            color: #aaa;
            margin-bottom: 25px;
            letter-spacing: 1px;
        }

        .message {
            max-width: 82%;
            padding: 13px 16px;
            font-size: 12px;
            line-height: 1.7;
            margin-bottom: 13px;
            border-radius: 16px;
        }

        .received {
            background: #f1f1ee;
            color: #333;
            border-bottom-left-radius: 4px;
        }

        .sent {
            background: #171717;
            color: white;
            margin-left: auto;
            border-bottom-right-radius: 4px;
        }

        .message-time {
            font-size: 9px;
            color: #aaa;
            text-align: right;
            margin-top: 6px;
        }

        .chat-footer {
            display: flex;
            align-items: center;
            gap: 10px;
            border: 1px solid #e8e8e5;
            border-radius: 30px;
            padding: 10px 13px;
        }

        .chat-footer p {
            color: #aaa;
            font-size: 11px;
            flex: 1;
        }

        .send-btn {
            width: 30px;
            height: 30px;
            background: #171717;
            color: white;
            border-radius: 50%;
            display: flex;
            justify-content: center;
            align-items: center;
            font-size: 12px;
        }

        /* FLOATING LABEL */

        .floating-label {
            position: absolute;
            bottom: 35px;
            left: -15px;
            background: white;
            border: 1px solid #eaeae7;
            border-radius: 16px;
            padding: 15px 20px;
            box-shadow: 0 15px 35px rgba(0,0,0,0.05);
            z-index: 3;
        }

        .floating-label p {
            font-size: 10px;
            color: #999;
            margin-bottom: 5px;
        }

        .floating-label h4 {
            font-size: 13px;
        }

        /* FEATURES */

        .features {
            max-width: 1180px;
            margin: auto;
            padding: 25px 50px 90px;
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 25px;
        }

        .feature {
            padding: 25px 0;
            border-top: 1px solid #dededb;
        }

        .feature h3 {
            font-size: 17px;
            margin-bottom: 10px;
        }

        .feature p {
            color: #888;
            font-size: 13px;
            line-height: 1.8;
            max-width: 290px;
        }

        /* FOOTER */

        footer {
            border-top: 1px solid #e5e5e2;
            max-width: 1180px;
            margin: auto;
            padding: 25px 50px;
            display: flex;
            justify-content: space-between;
            color: #999;
            font-size: 11px;
        }

        /* RESPONSIVE */

        @media (max-width: 900px) {
            .hero {
                grid-template-columns: 1fr;
                padding-top: 65px;
                gap: 65px;
            }

            .hero-content {
                max-width: 650px;
            }

            .hero-visual {
                padding: 10px 20px;
            }

            .floating-label {
                left: 0;
            }
        }

        @media (max-width: 600px) {
            nav {
                padding: 22px;
            }

            .nav-links {
                display: none;
            }

            .logo {
                font-size: 24px;
            }

            .logo span {
                display: none;
            }

            .btn {
                padding: 10px 15px;
                font-size: 11px;
            }

            .hero {
                padding: 55px 24px 70px;
            }

            h1 {
                font-size: 52px;
                letter-spacing: -3px;
            }

            .description {
                font-size: 14px;
            }

            .hero-actions {
                flex-wrap: wrap;
            }

            .chat-card {
                width: 100%;
                padding: 19px;
            }

            .floating-label {
                display: none;
            }

            .features {
                grid-template-columns: 1fr;
                padding: 20px 25px 60px;
                gap: 5px;
            }

            footer {
                padding: 22px 25px;
                flex-direction: column;
                gap: 10px;
            }
        }





</style>
