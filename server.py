from flask import Flask, render_template_string, request, jsonify
from flask_socketio import SocketIO
import eventlet
import os
from sorting_algorithms import SortingAlgorithms
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, template_folder=os.path.join(BASE_DIR, 'templates'),
                      static_folder=os.path.join(BASE_DIR, 'static'))
socketio = SocketIO(app, async_mode='eventlet')

# HTML Template
template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sorting Dojo</title>
    <style>
        body { font-family: Arial, sans-serif; }
        .algorithm { margin-bottom: 20px; }
        #leaderboard { margin-top: 20px; }
    </style>
</head>
<body>
    <h1>Sorting Dojo</h1>
    <div>
        <button onclick="startRace()">Start Race</button>
        <select id="datasetType">
            <option value="random">Random</option>
            <option value="nearly-sorted">Nearly Sorted</option>
            <option value="reversed">Reversed</option>
            <option value="duplicates">With Duplicates</option>
        </select>
        <div id="visualizations"></div>
    </div>
    <div id="leaderboard">
        <h2>Leaderboard</h2>
        <ul id="leaderboardList"></ul>
    </div>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.0.1/socket.io.js"></script>
    <script>
        const socket = io();
        socket.on('update', function(data) {
            document.getElementById('visualizations').innerHTML = data.html;
            updateLeaderboard(data.leaderboard);
        });

        function startRace() {
            const datasetType = document.getElementById('datasetType').value;
            socket.emit('start_race', { datasetType });
        }

        function updateLeaderboard(leaderboard) {
            const leaderboardList = document.getElementById('leaderboardList');
            leaderboardList.innerHTML = '';
            leaderboard.forEach((entry) => {
                const li = document.createElement('li');
                li.textContent = `${entry.algorithm}: ${entry.wins} wins`;
                leaderboardList.appendChild(li);
            });
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(template)

@socketio.on('start_race')
def handle_start_race(data):
    dataset_type = data['datasetType']
    size = 50
    sorting_algos = SortingAlgorithms()
    dataset = generate_dataset(size, dataset_type)
    results = sorting_algos.race_algorithms(dataset)

    # Emit the sorting progress to the client
    socketio.emit('update', {
        'html': generate_visuals_html(results),
        'leaderboard': sorting_algos.get_leaderboard()
    })

def generate_dataset(size, dataset_type):
    if dataset_type == 'random':
        # Use size up to 99 to avoid ValueError from random.sample when size > population
        sample_size = min(size, 99)
        return random.sample(range(1, 100), sample_size)
    elif dataset_type == 'nearly-sorted':
        data = list(range(1, size + 1))
        for _ in range(int(size * 0.1)):  # Shuffle 10% of the list
            i, j = random.sample(range(size), 2)
            data[i], data[j] = data[j], data[i]
        return data
    elif dataset_type == 'reversed':
        return list(range(size, 0, -1))
    elif dataset_type == 'duplicates':
        return [random.choice(range(1, 10)) for _ in range(size)]
    return []

def generate_visuals_html(results):
    html = ''
    for algo_name, data in results.items():
        html += f'<div class="algorithm"><h3>{algo_name}</h3>'
        progress = ''.join(['|' if x else '.' for x in data['progress']])
        html += f'<div>{progress}</div>'
        html += f'<div>Comparisons: {data["comparisons"]}</div>'
        html += f'<div>Swaps: {data["swaps"]}</div>'
        html += '</div>'
    return html

if __name__ == '__main__':
    socketio.run(app, port=5000)