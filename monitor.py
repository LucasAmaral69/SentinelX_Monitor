import time

from datetime import datetime

from ping3 import ping

from app import app

from models import db, Camera, Log

# =========================================
# VERIFICAR CAMERAS
# =========================================

def verificar_cameras():

    with app.app_context():

        cameras = Camera.query.all()

        for camera in cameras:

            try:

                resposta = ping(
                    camera.ip,
                    timeout=1
                )

                # =================================

                if resposta is None:

                    novo_status = "OFFLINE"

                elif resposta > 0.2:

                    novo_status = "WARNING"

                else:

                    novo_status = "ONLINE"

                # =================================

            except:

                novo_status = "OFFLINE"

            # =====================================
            # LOGS
            # =====================================

            if camera.status != novo_status:

                log = Log(

                    camera=camera.nome,

                    status=novo_status

                )

                db.session.add(log)

            # =====================================
            # LAST SEEN
            # =====================================

            if novo_status != "OFFLINE":

                camera.last_seen = datetime.utcnow()

            # =====================================

            camera.status = novo_status

        db.session.commit()

# =========================================

while True:

    verificar_cameras()

    time.sleep(5)