from flask import Flask, request, render_template
import hardware  

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    message = ""
    if request.method == 'POST':
        text = request.form.get('text', '')
        if text:
            print(f"\n[!] Primit de pe telefon: '{text}'")
            
            hardware.transmit_text(text) 
            message = text
            
    return render_template('index.html', message=message)

if __name__ == "__main__":
    print("=" * 50)
    print(" MOBILE APP SERVER RUNNING ")
    print("=" * 50)
    print("Deschide browserul pe telefon si intra pe IP-ul Pi-ului la portul 5000")
    print("Exemplu: http://192.168.1.15:5000")
    print("=" * 50)
    
    try:
        app.run(host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\nOprit de utilizator.")
    finally:
        # Safely shut down the GPIO pins using the function in hardware.py
        hardware.cleanup()
        print("GPIO eliberat. La revedere!")