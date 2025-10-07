from celery import Celery
from .config import settings
from .database import SessionLocal
from .models import Reel
from .meta_api import create_ig_media_container, publish_ig_container

celery = Celery("worker", broker=settings.REDIS_URL)

@celery.task(bind=True, max_retries=3)
def publish_reel_task(self, reel_id):
    db = SessionLocal()
    try:
        reel = db.query(Reel).get(reel_id)
        if not reel:
            return
        # reel.filename: aquí asumimos URL público (S3 presigned o público)
        creation_id = create_ig_media_container(reel.filename, reel.caption or "")
        publish_resp = publish_ig_container(creation_id)
        reel.ig_media_id = publish_resp.get("id")
        reel.status = "published"
        reel.logs = "Publicado OK"
        db.commit()
    except Exception as e:
        db.rollback()
        try:
            self.retry(exc=e, countdown=60)
        except Exception:
            reel.logs = str(e)
            reel.status = "failed"
            db.commit()
    finally:
        db.close()
