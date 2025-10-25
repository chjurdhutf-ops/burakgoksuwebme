from flask import Flask, render_template_string
 
app = Flask(__name__)
 
HTML_PAGE = """
 <!DOCTYPE html>
 <html lang="tr">
 <head>
     <meta charset="UTF-8">
     <meta name="viewport" content="width=device-width, initial-scale=1.0">
     <title>Burak Göksu | Yazılım ve Portföy</title>
     <style>
         :root {
             --bg1: #0f2027;
             --bg2: #203a43;
             --bg3: #2c5364;
             --text: white;
             --card-bg: rgba(255, 255, 255, 0.1);
             --accent: #00ffb3;
         }
         body.dark {
             --bg1: #ffffff;
             --bg2: #ececec;
             --bg3: #dcdcdc;
             --text: #0f2027;
             --card-bg: rgba(0, 0, 0, 0.1);
             --accent: #0077ff;
         }
         body {
             margin: 0;
             font-family: 'Poppins', sans-serif;
             background: linear-gradient(135deg, var(--bg1), var(--bg2), var(--bg3));
             color: var(--text);
             transition: background 1s ease, color 0.5s ease;
             overflow-x: hidden;
         }
         header {
             text-align: center;
             padding: 80px 20px 40px;
             animation: fadeIn 2s ease-in-out;
         }
         h1 {
             font-size: 2.5em;
             letter-spacing: 2px;
         }
         p.bio {
             font-size: 1.2em;
             opacity: 0.9;
             margin-top: 10px;
         }
         .toggle-btn {
             position: fixed;
             top: 20px;
             right: 20px;
             background: var(--card-bg);
             color: var(--accent);
             border: none;
             border-radius: 50px;
             padding: 10px 20px;
             font-weight: bold;
             cursor: pointer;
             transition: all 0.4s ease;
         }
         .toggle-btn:hover {
             background: var(--accent);
             color: var(--bg1);
             transform: scale(1.1);
         }
         .section {
             max-width: 1000px;
             margin: 40px auto;
             background: var(--card-bg);
             border-radius: 20px;
             padding: 30px;
             box-shadow: 0 0 20px rgba(255, 255, 255, 0.1);
             backdrop-filter: blur(10px);
             animation: slideUp 1.5s ease-out;
         }
         .section h2 {
             text-align: center;
             margin-bottom: 20px;
             color: var(--accent);
         }
         .projects, .links {
             display: flex;
             flex-wrap: wrap;
             justify-content: center;
             gap: 20px;
         }
         .card {
             background: var(--card-bg);
             border-radius: 15px;
             padding: 20px;
             width: 250px;
             text-align: center;
             transition: all 0.4s ease;
             overflow: hidden;
             position: relative;
         }
         .card img {
             width: 100%;
             border-radius: 10px;
             transition: transform 0.5s ease;
         }
         .card:hover img {
             transform: scale(1.1);
         }
         .card:hover {
             transform: translateY(-10px);
             box-shadow: 0 0 25px var(--accent);
         }
         a {
             text-decoration: none;
             color: var(--accent);
             font-weight: bold;
             transition: color 0.3s ease;
         }
         a:hover {
             color: white;
         }
         footer {
             text-align: center;
             padding: 30px;
             opacity: 0.8;
             font-size: 0.9em;
         }
         @keyframes fadeIn {
             from { opacity: 0; transform: translateY(-30px); }
             to { opacity: 1; transform: translateY(0); }
         }
         @keyframes slideUp {
             from { opacity: 0; transform: translateY(50px); }
             to { opacity: 1; transform: translateY(0); }
         }
     </style>
 </head>
 <body>
     <button class="toggle-btn" onclick="toggleMode()">🌗 Tema Değiştir</button>
     <header>
         <h1>Burak Göksu | Yazılım ve Portföy</h1>
         <p class="bio">Kod satırlarında geleceği yazan biri. Sessiz ama üretken. Burak Göksu.</p>
     </header>
 
     <section class="section">
         <h2>Projeler</h2>
         <div class="projects">
             <div class="card">
                 <img src="https://cdn-icons-png.flaticon.com/512/2721/2721292.png" alt="HTML Hesap Makinesi">
                 <p>HTML Hesap Makinesi</p>
             </div>
             <div class="card">
                 <img src="https://cdn-icons-png.flaticon.com/512/906/906334.png" alt="Yazılım Link Hub">
                 <p>Yazılım Link Hub</p>
             </div>
         </div>
     </section>
 
     <section class="section">
         <h2>Faydalı Linkler</h2>
         <div class="links">
             <div class="card"><a href="https://www.youtube.com/@programmingwithmosh" target="_blank">🎥 YouTube Kod Kanalı</a></div>
             <div class="card"><a href="https://www.trendyol.com/sr?q=monster%20notebook" target="_blank">💻 Monster Notebook (Trendyol)</a></div>
             <div class="card"><a href="https://www.w3schools.com" target="_blank">🌐 W3Schools</a></div>
         </div>
     </section>
 
     <footer>
         © 2025 Burak Göksu. Tüm hakları saklıdır.
     </footer>
 
     <script>
         function toggleMode() {
             document.body.classList.toggle("dark");
         }
     </script>
 </body>
 </html>
 """
 
@app.route("/")
def home():
     return render_template_string(HTML_PAGE)
 
if __name__ == "__main__":
     app.run(debug=True)