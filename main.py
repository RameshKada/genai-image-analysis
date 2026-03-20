from utils import analyze_image
import os

def main():
    print("\n=== Generative AI Image Analysis ===\n")

    # Take input from user
    image_path = input("Enter image path (example: images/test.jpg): ")

    # Check if file exists
    if not os.path.exists(image_path):
        print("\n❌ Error: Image file not found. Check the path.")
        return

    try:
        result = analyze_image(image_path)

        print("\n=== Analysis Result ===\n")
        print(result)

        # ✅ Create outputs folder if not exists
        os.makedirs("outputs", exist_ok=True)

        # ✅ Extract image name without extension
        image_name = os.path.splitext(os.path.basename(image_path))[0]

        # ✅ Create output file path
        output_file = f"outputs/{image_name}.txt"

        # ✅ Save result
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result)

        print(f"\n✅ Output saved as {output_file}")

    except Exception as e:
        print("\n❌ Error occurred:")
        print(e)


if __name__ == "__main__":
    main()