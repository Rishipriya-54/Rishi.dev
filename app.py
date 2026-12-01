
from flask import Flask, request, render_template_string

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        msg = request.form.get("message", "").strip()

        if not name or not email or not msg:
            message = "⚠️ Please enter full details."

        elif len(name) < 3:
            message = "⚠️ Name must contain at least 3 characters."

        elif len(msg) > 500:
            message = "👆 Message should not exceed 500 characters."

        elif "@" not in email:
            message = " ⚠️ Please enter a valid email."

        else:
            message = f"Thank you {name} 😊 for contacting me!"

        print(name)
        print(email)
        print(msg)
        
   
        

    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Portfolio</title>

        <style>
            html {
                scroll-behavior: smooth;
            }

            body {
                background-color: black;
                color: purple;
                font-family: Arial;
                text-align: center;
                margin: 0;
                font-size:45px;
            }

            nav {
                background-color:#20243a ;
                padding: 90px;
                display:flex;
                justify-content:space-between;
                align-items:center;
                
            }

            nav a {
                color: white;
                text-decoration: none;
                margin: 8px;
                font-size: 18px;
            }

            nav a:hover {
                color: yellow;
            }

            

            
            #Projectlist{
                 text-align:left;
                 display:table;
                 margin:0 auto;
                 }
            p{
            color:white;
            }

            input, textarea {
                padding: 15px;
                margin: 8px;
                border-radius: 15px;
            }

            button {
                padding: 10px;
                border-radius: 10px;
                background-color: #00BFFF;
                color: purple;
                border-color:blue;
            }

            button:hover {
                background-color: #87CEFA;
                color: black;
            }

            h1,h2{
            color:#87CEFA;
            }
            h3{
            color:#87CEFA;
            }
            
            #Home {
             padding: 10px 20px;
             border-radius:60px;
             margin:30px;
             border:2px solid blue;
             }
             
             
             #About{
             padding:10px 20px;
             margin:30px;
             border:2px solid blue;
    
             border-radius:60px;
             }
             
             #Skills{
             padding:10px 20px;
             border-radius:60px;
             margin:30px;
             border:2px solid blue;
             }
             
             
             #Projects{
             padding:10px 20px;
             margin:30px;
             border:2px solid blue;
             
             border-radius:60px;
             }
             
             
             #Contact{
             padding:10px 20px;
             margin:30px;
             border:2px solid blue;
             border-radius:60px;
             }
             
             
             /*section:target{
                   background-color:#00BFFF;
                   border-radius:60px;*/
                   
             }
             section{
             padding:10px;
             margin:30px;
             border:2px solid blue;
             
             }
             .buttons button{
                  padding:10px;
                  border-radius:10px;
                  background-color:rgba(65, 105, 225, 0.3);
                  color:white;
                  border-color:blue;
             }
             
           
             
         
                   
              h4{
              color:white;
              font-size:40px;
              }
        
                  
             
            
           
                  
                  
             
            
        </style>
    </head>

    <body>

        <nav>
            <div class="logo">
            <h3>MY PORTFOLIO</h3>
            <h4>RISHI.DEV</h4>
            
            </div>
            <a href="#Home">
            <button>Home</button>
            </a>
            <a href="#About">
            <button>About</button>
            </a>
            <a href="#Skills">
            <button>Skills</button>
            </a>
            <a href="#Projects">
            <button>Projects</button>
            </a>
            <a href="#Contact">
           
            <button>Contact</button>
            </a>
            
            
        </nav>
        <div class="buttons">
                <button>Explore my work</button>
          </div>
         
        
        
        <section id="Home">
            <h1>My Portfolio</h1>
            <p>Hello, I'am Y.Rishipriya</p>
            <p> I'am a Student.</p>
            <p>Welcome To My Portfolio Website.</p>
            <p>Python & Web Development learner.</p>
            
        </section>

        <section id="About">
            <h2>About</h2>
            <p>
                I am a student.
                I am learning Python and web development.
            </p>
        </section>

        <section id="Skills">
            <h2>My Skills</h2>
            
            
            <div class="buttons">
            <button>🐍 Python</button>
            <button>🌐 HTML</button>
            <button>🍶 Flask</button>
            <button>©️ C</button>
            <button>💠 C++</button>
            </div>
           
            
        </section>

        <section id="Projects">
            <h2>My Projects</h2>

            <div class="buttons">
                <button><p>🌐 Portfolio </p></button>
                <button><p>🎮 Pygame </p></button>
            </div>
        </section>

        <section id="Contact">
            <h2>Contact Me</h2>
            <p>If you want to get  more information about me!</p>
            <p>📩 You can contact me here↓</p>

            <form method="POST">

                <input type="text"
                       name="name"
                       placeholder="Enter your name:"
                       required>
                <br>

                <input type="text"
                       name="email"
                       placeholder="Enter your email:"
                       required>
                <br>

                <textarea name="message"
                          placeholder="Enter your message:"
                          minlength="5"
                          maxlength="500"
                          required></textarea>
                <br>

                <button type="submit">Submit</button>

            </form>

            <p id="message">{{ message }}</p>
        </section>

    </body>
    </html>
    """, message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

