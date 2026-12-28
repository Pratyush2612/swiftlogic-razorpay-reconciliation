import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    # Bind to 127.0.0.1 so the browser can open http://127.0.0.1:8000
    # (0.0.0.0 is not a valid address to visit in a browser)
    uvicorn.run("app.main:app", host="127.0.0.1", port=port, reload=True)
