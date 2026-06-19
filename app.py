from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html>
<head>
<title>Cloud Pizza Factory</title>

<style>

*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:'Segoe UI',sans-serif;
}

body{
background:#f8f9fa;
}

.hero{
height:100vh;
background:linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,.5)),
url('https://images.unsplash.com/photo-1513104890138-7c749659a591');
background-size:cover;
background-position:center;
display:flex;
justify-content:center;
align-items:center;
text-align:center;
color:white;
}

.hero-content h1{
font-size:70px;
margin-bottom:20px;
}

.hero-content p{
font-size:24px;
margin-bottom:30px;
}

.btn{
background:#ff5722;
padding:15px 35px;
color:white;
text-decoration:none;
border-radius:30px;
font-size:20px;
}

.section{
padding:70px 10%;
text-align:center;
}

.cards{
display:flex;
gap:30px;
justify-content:center;
flex-wrap:wrap;
margin-top:40px;
}

.card{
background:white;
padding:30px;
width:300px;
border-radius:20px;
box-shadow:0 5px 20px rgba(0,0,0,.15);
}

.card h3{
color:#ff5722;
margin-bottom:10px;
}

.stats{
background:#ff5722;
color:white;
padding:60px;
display:flex;
justify-content:space-around;
flex-wrap:wrap;
}

.stats h1{
font-size:50px;
}

.footer{
background:#111;
color:white;
padding:30px;
text-align:center;
}

</style>
</head>

<body>

<section class="hero">
<div class="hero-content">
<h1>🍕 Cloud Pizza Factory</h1>
<p>Fresh • Fast • Delicious • Delivered in Minutes</p>
<a href="#" class="btn">Order Now</a>
</div>
</section>

<section class="section">
<h1>Why Choose Us?</h1>

<div class="cards">

<div class="card">
<h3>🚀 Fast Delivery</h3>
<p>Get your favorite pizza delivered in under 30 minutes.</p>
</div>

<div class="card">
<h3>🍕 Premium Quality</h3>
<p>Fresh ingredients and authentic taste in every bite.</p>
</div>

<div class="card">
<h3>⭐ Customer Favorite</h3>
<p>Rated 4.9/5 by thousands of happy customers.</p>
</div>

</div>
</section>

<section class="stats">

<div>
<h1>10K+</h1>
<p>Orders Delivered</p>
</div>

<div>
<h1>500+</h1>
<p>Daily Customers</p>
</div>

<div>
<h1>50+</h1>
<p>Pizza Varieties</p>
</div>

</section>

<section class="section">
<h1>Today's Special Menu</h1>

<div class="cards">

<div class="card">
<h3>🍕 Paneer Tikka Pizza</h3>
<p>₹299</p>
</div>

<div class="card">
<h3>🍕 Farmhouse Pizza</h3>
<p>₹349</p>
</div>

<div class="card">
<h3>🍕 Mexican Green Wave</h3>
<p>₹399</p>
</div>

</div>
</section>

<div class="footer">
Powered by Docker 🐳 & Kubernetes ☸️
<br>
Cloud Pizza Factory © 2026
</div>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)