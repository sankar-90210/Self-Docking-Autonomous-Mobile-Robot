from setuptools import find_packages, setup

package_name = 'amrbot_scripts'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='sankarcodes',
    maintainer_email='sankarnair0901@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'read_lidar = amrbot_scripts.read_lidar:main',
            'read_imu = amrbot_scripts.read_imu:main',
            'read_camera = amrbot_scripts.read_camera:main',
            'detect_marker = amrbot_scripts.detect_marker:main',
            'maze_solver = amrbot_scripts.maze_solver:main',
            'auto_dock_undock = amrbot_scripts.auto_dock_undock:main',  
            'docking_with_patrolling = amrbot_scripts.docking_with_patrolling:main',  
            'docking_with_battery = amrbot_scripts.docking_with_battery:main'        
        ],
    },
)
