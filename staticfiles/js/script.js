// Example updatePost function
function updatePost(postId, updatedData) {
    const token = localStorage.getItem("access_token");  // Or replace with your token string
  
    fetch(`http://127.0.0.1:8000/api/posts/${postId}/update/`, {
      method: "PUT",  // Use "PATCH" if only updating partial fields
      headers: {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + token
      },
      body: JSON.stringify(updatedData)
    })
    .then(response => {
      if (response.ok) {
        return response.json();
      } else {
        return response.json().then(data => {
          throw new Error(data.detail || "Failed to update post");
        });
      }
    })
    .then(data => {
      alert("Post updated successfully!");
      console.log(data);  // Updated post data
    })
    .catch(error => {
      alert("Error: " + error.message);
    });
  }
  