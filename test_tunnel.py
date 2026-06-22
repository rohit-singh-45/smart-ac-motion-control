from pyngrok import ngrok

# Create a tunnel to port 8080 (or the port your app uses)
public_url = ngrok.connect(8080)
print("Public URL:", public_url)

# Keep the program running so the tunnel stays open
input("Press Enter to exit...\n")
