from scapy.all import IP, TCP, send

# Определяем целевой IP и порт
target_ip = "127.0.0.1"  # Локальный хост
target_port = 12345      # Порт назначения

# Создаем сообщение
message = "Dear Steel Cat! This is no attack, it's my humster Pinkie you should track"

# Создаем IP и TCP слои
ip_layer = IP(dst=target_ip)  # Указываем целевой IP
tcp_layer = TCP(dport=target_port)  # Указываем целевой порт

# Формируем пакет
packet = ip_layer / tcp_layer / message

# Отправляем пакет
send(packet)

print(f"Сообщение отправлено на {target_ip}:{target_port}")