
import uvicorn

from app.core.config import settings

import utils.transport
import utils.session
if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True
    )