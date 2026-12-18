Import("env")
import shutil
import os


def copy_firmware_to_build(source, target, env):
    output_dir = os.path.join(env.get("PROJECT_DIR"), "build")
    platform_build_dir = env.subst("$BUILD_DIR")
    framework_dir = env.PioPlatform().get_package_dir("framework-arduinoespressif32")

    if not framework_dir:
        raise RuntimeError("Could not locate framework-arduinoespressif32 package.")

    os.makedirs(output_dir, exist_ok=True)
    images = {
        "firmware_latest.bin": str(target[0]),
        "bootloader_latest.bin": os.path.join(platform_build_dir, "bootloader.bin"),
        "partitions_latest.bin": os.path.join(platform_build_dir, "partitions.bin"),
        "boot_app0_latest.bin": os.path.join(
            framework_dir, "tools", "partitions", "boot_app0.bin"
        ),
    }

    for filename, image_source in images.items():
        if not os.path.isfile(image_source):
            raise FileNotFoundError(f"Required firmware image not found: {image_source}")

        image_dest = os.path.join(output_dir, filename)
        shutil.copy2(image_source, image_dest)
        print(f"Firmware image copied to: {image_dest}")

env.AddPostAction("$BUILD_DIR/${PROGNAME}.bin", copy_firmware_to_build)
