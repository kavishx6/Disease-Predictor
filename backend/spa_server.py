#!/usr/bin/env python3
"""
Simple HTTP server for serving React SPA files with proper routing support.
Serves static files from the React build directory and handles SPA routing.
"""

import http.server
import socketserver
import os
import mimetypes
from urllib.parse import urlparse

class SPAHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP request handler for Single Page Applications"""
    
    def __init__(self, *args, **kwargs):
        # Set the directory to serve files from
        self.build_dir = "/Users/name/kavishGP/frontend/disease-prediction-frontend/build"
        super().__init__(*args, directory=self.build_dir, **kwargs)
    
    def do_GET(self):
        """Handle GET requests with SPA routing support"""
        parsed_path = urlparse(self.path)
        file_path = parsed_path.path.lstrip('/')
        
        # If no file specified, serve index.html
        if not file_path or file_path == '/':
            file_path = 'index.html'
        
        # Full path to the requested file
        full_path = os.path.join(self.build_dir, file_path)
        
        # Check if file exists
        if os.path.isfile(full_path):
            # File exists, serve it normally
            self.path = '/' + file_path
            return super().do_GET()
        else:
            # File doesn't exist, check if it's a directory with index.html
            if os.path.isdir(full_path):
                index_path = os.path.join(full_path, 'index.html')
                if os.path.isfile(index_path):
                    self.path = '/' + file_path + '/index.html'
                    return super().do_GET()
            
            # For SPA routing, serve index.html for non-existent routes
            # This allows React Router to handle the routing
            self.path = '/index.html'
            return super().do_GET()
    
    def guess_type(self, path):
        """Guess the type of a file based on its URL"""
        mimetype, encoding = mimetypes.guess_type(path)
        
        # Handle specific file types
        if path.endswith('.js'):
            return 'application/javascript'
        elif path.endswith('.css'):
            return 'text/css'
        elif path.endswith('.json'):
            return 'application/json'
        elif path.endswith('.html'):
            return 'text/html'
            
        return mimetype

def run_server():
    """Run the SPA server"""
    PORT = 3002
    
    # Check if build directory exists
    build_dir = "/Users/name/kavishGP/frontend/disease-prediction-frontend/build"
    if not os.path.exists(build_dir):
        print(f"Error: Build directory does not exist: {build_dir}")
        print("Please run 'npm run build' in the React project first.")
        return
    
    try:
        with socketserver.TCPServer(("", PORT), SPAHandler) as httpd:
            print(f"SymptoScan Frontend Server running at http://localhost:{PORT}/")
            print(f"Serving files from: {build_dir}")
            print("Press Ctrl+C to stop the server")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"Error: Port {PORT} is already in use.")
            print("Please stop the existing server or use a different port.")
        else:
            print(f"Error starting server: {e}")

if __name__ == "__main__":
    run_server()
