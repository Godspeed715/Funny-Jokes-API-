import httpx
from flask import Flask, jsonify
from flask_cors import CORS


app = Flask(__name__)
CORS(app)
url = 'https://v2.jokeapi.dev/joke/Any?type=single'

async def fetch_data(url):
    # Uses httpx to make an asynchronous HTTP GET request to the specified URL and returns the joke from the response.
    async with httpx.AsyncClient() as client:
        print(f"Starting request ...")
        # Makes an asynchronous GET request to the specified URL and waits for the response.
        response = await client.get(url)
        # Parses the JSON response and extracts the joke from the data.
        data = response.json()
        print(f"Finished request !")
        # Returns the joke from the response data.
        return data.get("joke")

@app.route('/joke')
async def get_joke():
    return jsonify({"joke": await fetch_data(url)})

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    app.run(debug=True)
