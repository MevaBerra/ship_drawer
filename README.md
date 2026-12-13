# ship_drawer

ROS 2 Foxy + Gazebo Classic: gemi modeli ile ay-yildiz rotasi cizimi.

## Calistirma (her biri ayri terminal)

1. Gazebo: ros2 launch ship_drawer ship_world.launch.py
2. Yildiz node: ros2 run ship_drawer star_node
3. Hilal node: ros2 run ship_drawer crescent_node
4. Servis (her kosede): rqt > Plugins > Services > Service Caller > /continue_star > Call
5. Geri bildirim: ros2 topic echo /star_remaining

## Node'lar

- crescent_node: hilali cizer, bitince /crescent_done = true yayinlar, /crescent_remaining yayinlar.
- star_node: /crescent_done ile tetiklenir, her kosede durur, /continue_star servisini bekler, /star_remaining yayinlar.
