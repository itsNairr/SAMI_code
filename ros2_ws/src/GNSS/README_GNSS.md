run
```bash
cd ~/ros2_ws
source /opt/ros/humble/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
```

After a sucessful build
```bash
source ~/ros2_ws/install/setup.bash
ros2 launch gnss_bringup gnss.launch.py
```