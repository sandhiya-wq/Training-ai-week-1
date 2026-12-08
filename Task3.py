
"""Task 1 - REST Calls and Status Codes (JSONPlaceholder + requests).""" 
import requests 

BASE_URL = "https://jsonplaceholder.typicode.com" 

def explain_status(code): 
 """Return a friendly message for common HTTP status codes.""" 
 messages = { 
 200: "OK", 
 201: "Created", 
 400: "Bad request", 
 401: "Unauthorized", 
 404: "Not found", 
 500: "Server error", 
 } 
 return messages.get(code, "Unknown status") 

# ---------- 1. GET /users - first 5 users ---------- 
response = requests.get(f"{BASE_URL}/users", timeout=10) 
users = response.json() 
for user in users[:5]: 
 print(f"{user['id']} - {user['name']} - {user['email']}") 

# ---------- 2. POST /posts ---------- 
new_post = {"title": "My first post", "body": "Hello REST!", "userId": 1} 
response = requests.post(f"{BASE_URL}/posts", json=new_post, timeout=10) 
print(f"POST: {response.status_code}, id: {response.json()['id']}") 

# ---------- 3. PUT, PATCH, DELETE /posts/1 ---------- 
put_resp = requests.put( 
 f"{BASE_URL}/posts/1", 
 json={"id": 1, "title": "Updated title", "body": "Updated body", "userId": 1}, 
 timeout=10, 
) 
patch_resp = requests.patch( 
 f"{BASE_URL}/posts/1", json={"title": "Patched title"}, timeout=10 
) 
delete_resp = requests.delete(f"{BASE_URL}/posts/1", timeout=10) 
print( 
 f"PUT: {put_resp.status_code} | " 
 f"PATCH: {patch_resp.status_code} | " 
 f"DELETE: {delete_resp.status_code}" 
) 

# ---------- 4. GET /posts/9999 - not found ---------- 
response = requests.get(f"{BASE_URL}/posts/9999", timeout=10) 
print(f"GET /posts/9999 -> {response.status_code} {explain_status(response.status_code)}") 

# ---------- 5. explain_status demo ---------- 
for code in (200, 201, 400, 401, 404, 500): 
 print(f"{code}: {explain_status(code)}") 