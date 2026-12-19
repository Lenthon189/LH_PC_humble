# 基于官方 ROS 2 Humble 完整桌面版（自带 RViz2 等图形工具）
FROM osrf/ros:humble-desktop-full

# 避免 apt 安装时弹出交互式确认，并设置 UTF-8 编码防乱码
ENV DEBIAN_FRONTEND=noninteractive     LANG=C.UTF-8     LC_ALL=C.UTF-8     ROS_DOMAIN_ID=0

# 安装建图、地图服务、导航栈以及画图脚本所需的 Python 库
RUN apt-get update && apt-get install -y --no-install-recommends     ros-humble-slam-toolbox     ros-humble-nav2-map-server     ros-humble-navigation2     ros-humble-nav2-bringup     python3-pil     python3-numpy     vim     && rm -rf /var/lib/apt/lists/*

# 配置终端启动时自动加载 ROS 2 环境变量和工作空间
RUN echo "source /opt/ros/humble/setup.bash" >> /root/.bashrc &&     echo "if [ -f /ros2_ws/install/setup.bash ]; then source /ros2_ws/install/setup.bash; fi" >> /root/.bashrc

WORKDIR /Logistics_Handing_ws
CMD ["/bin/bash"]
