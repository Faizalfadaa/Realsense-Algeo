import pyrealsense2 as rs
import math

pipeline = rs.pipeline()
config = rs.config()
config.enable_stream(rs.stream.depth, 640, 480, rs.format.z16, 30)
profile = pipeline.start(config)

for _ in range(10):
    frames = pipeline.wait_for_frames()

frames = pipeline.wait_for_frames()
depth_frame = frames.get_depth_frame()

depth_profile = depth_frame.profile.as_video_stream_profile()
intr = depth_profile.get_intrinsics()

fx = intr.fx
fy = intr.fy
cx = intr.ppx
cy = intr.ppy
width = intr.width
height = intr.height

print("===== Intrinsics =====")
print("- focal length:")
print("  fx =", fx)
print("  fy =", fy)
print("- principle point:")
print("  cx =", cx)
print("  cy =", cy)

u = width // 2
v = height // 2

Z = depth_frame.get_distance(u, v)

print("===============================")
print("Pixel center: u =", u, "v =", v)
print("Depth Z =", Z, "m")
print("===============================")

if Z == 0:
    print("No valid depth at center pixel")
else:
    X = (u - cx) / fx * Z
    Y = (v - cy) / fy * Z

    d = math.sqrt(X*X + Y*Y + Z*Z)
    print("===== 3D Distance =====")
    print("X =", X)
    print("Y =", Y)
    print("3D distance (d) =", d, "meter")

pipeline.stop()
