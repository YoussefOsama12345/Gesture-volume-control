import cv2

def draw_volume_bar(img, vol_percent, pos=(50, 150), size=(30, 200), color=(0, 255, 0), bg_color=(50, 50, 50)):
    """
    Draws a volume bar on the image.
    - img: the frame image
    - vol_percent: volume percentage (0 - 100)
    - pos: (x, y) position of the bottom-left corner of the bar
    - size: (width, height) size of the bar
    - color: color of the filled part (volume level)
    - bg_color: background color of the bar (empty part)
    """
    x, y = pos
    w, h = size


    cv2.rectangle(img, (x, y - h), (x + w, y), bg_color, cv2.FILLED)

    filled_h = int(h * (vol_percent / 100))

    cv2.rectangle(img, (x, y - filled_h), (x + w, y), color, cv2.FILLED)

    cv2.rectangle(img, (x, y - h), (x + w, y), (255, 255, 255), 2)
