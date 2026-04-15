from setuptools import setup

package_name = 'burger_bringup'

setup(
    name=package_name,
    version='0.1.0',
    packages=[],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', [
            'launch/gazebo.launch.py',
            'launch/slam.launch.py',
            'launch/navigation.launch.py',
            'launch/spawn_robot.launch.py',
        ]),
        ('share/' + package_name + '/config', [
            'config/nav2_params.yaml',
            'config/mapper_params_online_async.yaml',
        ]),
        ('share/' + package_name + '/worlds', ['worlds/custom_world.world']),
        ('share/' + package_name + '/rviz', ['rviz/nav2.rviz']),
    ],
    install_requires=['setuptools'],
    zip_safe=False,
    maintainer='Your Name',
    maintainer_email='user@example.com',
    description='Launch and bringup files for burger robot',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={},
)
