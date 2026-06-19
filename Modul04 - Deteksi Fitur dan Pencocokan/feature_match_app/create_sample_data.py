import cv2
import numpy as np
from pathlib import Path

base = Path(__file__).resolve().parent

templates = base / 'data' / 'templates'
query_dir = base / 'data' / 'query'
for p in [templates, query_dir]:
    p.mkdir(parents=True, exist_ok=True)

# Create 3 template images with distinct shapes and text
for name, color, shape in [
    ('objek_A', (200, 50, 50), 'circle'),
    ('objek_B', (50, 200, 50), 'rectangle'),
    ('objek_C', (50, 50, 200), 'line'),
]:
    img = np.ones((300, 200, 3), dtype=np.uint8) * 220
    if shape == 'circle':
        cv2.circle(img, (100, 150), 60, color, -1)
        cv2.circle(img, (100, 150), 30, (255, 255, 255), -1)
    elif shape == 'rectangle':
        cv2.rectangle(img, (35, 70), (165, 230), color, -1)
        cv2.rectangle(img, (60, 100), (140, 200), (255, 255, 255), -1)
    else:
        cv2.line(img, (20, 250), (180, 50), color, 15)
        cv2.line(img, (20, 50), (180, 250), (255, 255, 255), 15)
    cv2.putText(img, name, (10, 290), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
    cv2.imwrite(str(templates / f'{name}.jpg'), img)

# Create a query image using some sample labels
labels = ['apel', 'buku', 'kursi', 'meja', 'botol']
for label in labels:
    img = np.ones((200, 200, 3), dtype=np.uint8) * 230
    for _ in range(15):
        x, y = np.random.randint(10, 190), np.random.randint(10, 190)
        cv2.circle(img, (x, y), np.random.randint(8, 20), tuple(np.random.randint(50, 220, 3).tolist()), -1)
    cv2.putText(img, label, (10, 180), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
    cv2.imwrite(str(query_dir / f'query_{label}.jpg'), img)

print('Created template images in', templates)
print('Created query images in', query_dir)
