# Funny-Jokes-API

A lightweight Flask API that fetches and serves funny jokes from the JokeAPI.

## Features

- **Async HTTP Requests**: Uses `httpx` for asynchronous API calls
- **CORS Support**: Enabled for cross-origin requests
- **Simple REST Endpoint**: Easy-to-use `/joke` endpoint
- **JSON Response**: Returns jokes in JSON format

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/Funny-Jokes-API.git
   cd Funny-Jokes-API
   ```

2. Install dependencies:
   ```bash
   pip install flask flask-cors httpx
   ```

## Usage

1. Run the application:
   ```bash
   python main.py
   ```

2. The API will start on `http://localhost:5000`

### Endpoints

#### Get a Random Joke
- **URL**: `/joke`
- **Method**: `GET`
- **Response**:
  ```json
  {
    "joke": "Why did the scarecrow win an award? Because he was outstanding in his field!"
  }
  ```

## How It Works

The API:
1. Makes an asynchronous request to [JokeAPI](https://jokeapi.dev/)
2. Fetches a single random joke
3. Returns the joke as a JSON response
4. Supports CORS for frontend integration

## Technologies

- **Framework**: Flask
- **HTTP Client**: httpx (async)
- **CORS**: flask-cors
- **External API**: JokeAPI v2

## Requirements

- Python 3.7+
- flask
- flask-cors
- httpx
