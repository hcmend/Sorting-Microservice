import zmq
import json

def sort_logic(data, sort_type):
    # Core sorting logic
    if sort_type == "increasing":
        return sorted(data)
    elif sort_type == "decreasing":
        return sorted(data, reverse=True)
    elif sort_type == "alphabetical":
        # Ensures a predictable sort regardless of case
        return sorted(data, key=lambda x: str(x).lower())
    else:
        raise ValueError(f"Unsupported sort_type: {sort_type}")

def start_server():
    context = zmq.Context()
    socket = context.socket(zmq.REP)
    socket.bind("tcp://*:5557") # Different port than the clothing service
    print("Sorting Microservice is running on port 5557...")

    while True:
        message = socket.recv_string()
        try:
            request = json.loads(message)
            list_data = request.get("list_data", [])
            sort_type = request.get("sort_type", "increasing")

            result = sort_logic(list_data, sort_type)
            socket.send_string(json.dumps({"sorted_list": result}))
            
        except Exception as e:            
            socket.send_string(json.dumps({"error": str(e)}))

if __name__ == "__main__":
    start_server()