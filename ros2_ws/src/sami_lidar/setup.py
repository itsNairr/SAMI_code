from setuptools import find_packages, setup

package_name = 'sami_lidar'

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
    maintainer='hanna',
    maintainer_email='21hlnv@queensu.ca',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
    'console_scripts': [
        'lidar_subscriber = sami_lidar.lidar_subscriber:main',
        'lidar_subscriber2 = sami_lidar.lidar_subscriber2:main',
        'lidar_subscriber_combined = sami_lidar.lidar_subscriber_combined:main',
        
        ],
    },
)
