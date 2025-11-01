from http.server import BaseHTTPRequestHandler, HTTPServer

a = 0

class VulnerableHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        global a 
        #Simulate a long processing time (2 secs)
        import time
        time.sleep(2)
        
        
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        st = str(a)
        self.wfile.write(b'Hello World' + st.encode('utf-8'))
        a+=1
        
def run(server_class=HTTPServer, handler_class=VulnerableHTTPRequestHandler, port=8000):
    server_address = ('192.168.1.10', port)
    httpd = server_class(server_address, handler_class)
    print(f"Starting httpd on port {port} ...")
    httpd.serve_forever()
    
if __name__=="__main__":
    run()
    
    