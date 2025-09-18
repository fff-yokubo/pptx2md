import os
import datetime
from logging import getLogger, StreamHandler, FileHandler, Formatter, DEBUG

def customLogger(module_name: str):
    # 呼び出したモジュール名がセットされるようにする
    logger = getLogger(module_name)
    # ログレベルの定義
    logger.setLevel(DEBUG)
    # 出力されるログの表示内容を定義
    formatter = Formatter(
        "%(asctime)s\t%(name)s\t%(levelname)s\t%(lineno)s\t%(message)s"
    )
    # 標準出力のhandlerをセット
    stream_handler = StreamHandler()
    stream_handler.setLevel(DEBUG)
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)
    # ファイル出力のhandlerをセット
    logs_dir_name = "logs"
    os.makedirs(logs_dir_name, exist_ok=True)
    dt_now_jst_aware = datetime.datetime.now(
        datetime.timezone(datetime.timedelta(hours=9))
    )
    file_name = dt_now_jst_aware.strftime("%Y%m%d_%H%M%S") + ".log"
    file_path = os.path.join(logs_dir_name, file_name)
    file_handler = FileHandler(file_path)
    file_handler.setLevel(DEBUG)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    return logger