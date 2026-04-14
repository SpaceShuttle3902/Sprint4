import json


class GameRecorder:
    def __init__(self):
        self.recording = {
            "board_type": None,
            "board_size": None,
            "mode": None,
            "actions": []
        }

    def start_new_recording(self, board_type, board_size, mode):
        self.recording = {
            "board_type": board_type,
            "board_size": board_size,
            "mode": mode,
            "actions": []
        }

    def record_move(self, r1, c1, r2, c2):
        self.recording["actions"].append({
            "type": "move",
            "from": [r1, c1],
            "to": [r2, c2]
        })

    def save_to_file(self, filename):
        with open(filename, "w") as f:
            json.dump(self.recording, f, indent=4)

    def load_from_file(self, filename):
        with open(filename, "r") as f:
            return json.load(f)
        
class GameReplayer:
    def __init__(self, recording):
        self.recording = recording
        self.actions = recording["actions"]
        self.index = 0

    def has_next_action(self):
        return self.index < len(self.actions)
    
    def get_next_action(self):
        if not self.has_next_action():
            return None
        action = self.actions[self.index]
        self.index += 1
        return action