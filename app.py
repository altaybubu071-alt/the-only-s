from flask import Flask, render_template_string, request
import os

app = Flask(__name__)

# TÜM HATALARI ÖNLEYEN VE ÖN YÜKLEME YAPAN KOD
HTML_KODU = """
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>THE TESTED COMPANY</title>
    <style>
        body { background: #000; color: #ff0000; font-family: 'Courier New', monospace; margin: 0; overflow: hidden; height: 100vh; width: 100vw; display: flex; justify-content: center; align-items: center; }
        .warning { text-align: center; z-index: 10; width: 90%; }
        h1 { font-size: 2em; letter-spacing: 4px; margin: 10px 0; color: #fff; font-weight: 900; }
        .ip-box { color: #ff0000; font-size: 2.2em; border: 2px solid #fff; padding: 15px; display: inline-block; margin: 25px 0; background: rgba(255,255,255,0.05); }
        
        /* Buton: Video arkada hazır olana kadar basılamaz */
        #go { 
            background: #ff0000; color: #fff; border: none; padding: 20px 50px; 
            font-size: 1.5em; font-weight: bold; cursor: pointer; 
            letter-spacing: 5px; margin-top: 30px; border-radius: 5px; 
            opacity: 0.3; pointer-events: none; transition: 0.5s;
        }
        
        #video-wrapper { position: absolute; top: 0; left: 0; width: 100%; height: 100%; display: none; background: #000; z-index: 100; overflow: hidden; }
        #player { position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 155%; height: 155%; pointer-events: none; }
        #loading-msg { color: #444; font-size: 0.8em; margin-top: 15px; }
    </style>
</head>
<body>
    <div class="warning" id="screen1">
        <h1>THE TESTED COMPANY</h1>
        <div class="ip-box">YOUR IP IS LOGGED: {{ ip }}</div>
        <br>
        <button id="go">HELP!</button>
        <div id="loading-msg">CONNECTING TO SECURE SERVER...</div>
    </div>
    <div id="video-wrapper"><div id="player"></div></div>

    <script src="https://www.youtube.com/iframe_api"></script>
    <script>
        var player;
        var readyToStrike = false;

        function onYouTubeIframeAPIReady() {
            player = new YT.Player('player', {
                videoId: 'ttt1ZngeN_A',
                playerVars: { 'autoplay': 0, 'controls': 0, 'showinfo': 0, 'modestbranding': 1, 'rel': 0, 'playsinline': 1, 'enablejsapi': 1 },
                events: { 'onReady': onPlayerReady }
            });
        }

        function onPlayerReady(event) {
            // Arka planda sessizce ön yükleme yap
            event.target.mute();
            event.target.playVideo();
            
            setTimeout(() => {
                event.target.pauseVideo();
                readyToStrike = true;
                document.getElementById('go').style.opacity = "1";
                document.getElementById('go').style.pointerEvents = "auto";
                document.getElementById('loading-msg').innerHTML = "SYSTEM READY";
            }, 3000); // 3 saniye tampon süresi
        }

        document.getElementById('go').addEventListener('click', function() {
            if(readyToStrike) {
                document.getElementById('screen1').style.display = 'none';
                document.getElementById('video-wrapper').style.display = 'block';
                player.unMute();
                player.playVideo();
            }
        });
    </script>
</body>
</html>
"""

# TÜM HATALARI YAKALAYAN ROTA
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def home(path):
    try:
        ip = request.headers.get('X-Forwarded-For', request.remote_addr).split(',')[0]
        return render_template_string(HTML_KODU, ip=ip)
    except:
        return render_template_string(HTML_KODU, ip="DETECTING...")

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 10000)))
