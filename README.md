<h1>SwasthAI</h1>

<p>SwasthAI is a healthcare-focused web application built using FastAPI and modern backend technologies. It allows patients to connect with doctors, book appointments, and manage their health-related data efficiently.</p>

<hr>

<h2>Features</h2>
<ul>
<li>Doctor Registration & Management</li>
<li>Patient/User Registration & Authentication</li>
<li>Appointment Booking System (Many-to-Many Relationship)</li>
<li>Real-time Notifications for Doctors (WebSocket support)</li>
<li>Secure Data Handling (Password & Sensitive Data Hashing)</li>
<li>Scalable Backend with FastAPI & SQLAlchemy</li>
</ul>

<hr>

<h2> Tech Stack</h2>
<ul>
<li><b>Backend Framework:</b> FastAPI</li>
<li><b>Database:</b> SQLite / PostgreSQL</li>
<li><b>ORM:</b> SQLAlchemy</li>
<li><b>Authentication:</b> JWT / OAuth2 (if implemented)</li>
<li><b>Real-time Communication:</b> WebSockets</li>
<li><b>Vector Database:</b> Pinecone</li>
<li><b>RAG Framework:</b> LangChain</li>
<li><b>Language:</b> Python</li>
</ul>

<hr>

<h2> Project Structure</h2>
<pre>
SWASTHAI/
│── db/
│   ├── database.py
│   ├── db_doctor.py
│   ├── db_user.py
│   ├── hash.py
│   ├── models.py
│
│── forms/
│   ├── book_doctor.html
│   ├── create_doctor.html
│   ├── create_user.html
│   ├── delete_doctor.html
│   ├── delete_user.html
│   ├── FAQragment.html
│   ├── find_doctor.html
│   ├── find_user.html
│   ├── success.html
│   ├── update_doctor.html
│   ├── update_user.html
│
│── routers/
│   ├── associate.py
│   ├── doctors.py
│   ├── firstAidragmodel.py
│   ├── index_router.py
│   ├── users.py
│
│── templates/
│   ├── index.html
│
│── .env
│── .gitignore
│── index_data.py
│── main.py
│── requirements.txt
│── sample.pdf
│── schemas.py
│── users_database.db
</pre>

<hr>

<h2>Installation & Setup</h2>

<h3>1️ Clone the Repository</h3>
<pre>git clone https://github.com/your-username/SwasthAI.git
cd SwasthAI</pre>

<h3>2️ Create Virtual Environment</h3>
<pre>python -m venv venv
venv\\Scripts\\activate   (Windows)
source venv/bin/activate (Linux/Mac)</pre>

<h3>3️ Install Dependencies</h3>
<pre>pip install -r requirements.txt</pre>

<h3>4️ Run the Server</h3>
<pre>uvicorn main:app --reload</pre>

<hr>

<h2>API Endpoints</h2>

<h3>User APIs</h3>
<ul>
<li><b>POST</b> /user/create_user → Create a new user</li>
<li><b>GET</b> /user/find_user?aadhar=XXXX → Get user by Aadhaar</li>
<li><b>PUT</b> /user/update_user?aadhar=XXXX → Update user</li>
<li><b>DELETE</b> /user/delete_user/?aadhar=XXXX → Delete user</li>
</ul>

<h4>User Form Routes</h4>
<ul>
<li>GET /user/create → Create user form</li>
<li>GET /user/find → Find user form</li>
<li>GET /user/update → Update user form</li>
<li>GET /user/delete → Delete user form</li>
</ul>

<h3>Doctor APIs</h3>
<ul>
<li><b>POST</b> /doctor/create_doctor → Create doctor</li>
<li><b>GET</b> /doctor/find_doctor/{username} → Get doctor</li>
<li><b>PUT</b> /doctor/update_doctor/{email} → Update doctor</li>
<li><b>DELETE</b> /doctor/delete_doctor?email=XXXX → Delete doctor</li>
</ul>

<h4>Doctor Form Routes</h4>
<ul>
<li>GET /doctor/create → Create doctor form</li>
<li>GET /doctor/find → Find doctor form</li>
<li>GET /doctor/update → Update doctor form</li>
<li>GET /doctor/delete → Delete doctor form</li>
</ul>

<hr>

<h2>AI & RAG Integration</h2>
<ul>
<li>LangChain is used to build the RAG pipeline</li>
<li>Pinecone is used as a vector database for storing embeddings</li>
<li>Enables intelligent responses based on medical documents</li>
<li>Supports semantic search for better assistance</li>
</ul>

<hr>

<h2>Security</h2>
<ul>
<li>Passwords are hashed using bcrypt</li>
<li>Sensitive data like Aadhaar numbers can be hashed</li>
<li>JWT-based authentication (if enabled)</li>
</ul>

<hr>

<h2>📈 Future Improvements</h2>
<ul>
<li>📱 Mobile App Integration</li>
<li>🤖 Advanced AI Recommendations</li>
<li>📊 Doctor Dashboard Analytics</li>
<li>💳 Payment Integration</li>
</ul>

<hr>

<h2>🤝 Contributing</h2>
<p>Contributions are welcome! Fork the repo and create a pull request.</p>

<hr>



<hr>

<h2>💡 Author</h2>
<p>Developed by Mohammed Pithawala</p>

<p>⭐ If you like this project, give it a star on GitHub!</p>
