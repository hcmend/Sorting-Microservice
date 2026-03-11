# Sorting-Microservice
This microservice provides a centralized sorting service that can be used by other microservices to sort lists of data. It supports numeric sorting in increasing or decreasing order as well as sorting alphabetically.

## Example Call
To request a sorting operation, send a JSON string to the microservice over ZMQ to the service's port (default 5557) with the following format: 
```json
{
    "list_data": [50.5, 10.0, 100.2, 5.0],
    "sort_type": "decreasing"
}
```

```python
import zmq
import json

context = zmq.Context()
socket = context.socket(zmq.REQ)
socket.connect("tcp://localhost:5557")
request_data = {
    "list_data": [50.5, 10.0, 100.2, 5.0],
    "sort_type": "decreasing"
}
socket.send_string(json.dumps(request_data))
response = socket.recv_string()
```

## Example Response
The microservice will return a JSON string with a "sorted_list" key containing the sorted data:
```json
{
    "sorted_list": [100.2, 50.5, 10.0, 5.0]
}
```
If an unsupported sort type is requested or the data is invalid, the microservice will return an error message:
```json
{
    "error": "Unsupported sort type: 'by_color'. Use 'increasing', 'decreasing', or 'alphabetical'."
}
```