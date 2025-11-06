# # augment_dataset.py

# import os
# from tensorflow.keras.preprocessing.image import ImageDataGenerator, load_img, img_to_array

# dataset_path = 'dataset/'
# target_count = 80  # Target image count per class

# datagen = ImageDataGenerator(
#     rotation_range=30,
#     width_shift_range=0.2,
#     height_shift_range=0.2,
#     shear_range=0.2,
#     zoom_range=0.2,
#     horizontal_flip=True,
#     fill_mode='nearest'
# )

# for class_folder in os.listdir(dataset_path):
#     class_path = os.path.join(dataset_path, class_folder)
#     if not os.path.isdir(class_path): continue

#     images = [f for f in os.listdir(class_path) if f.lower().endswith(('jpg', 'jpeg', 'png'))]
#     current_count = len(images)
#     needed = target_count - current_count

#     print(f"\n🌿 {class_folder}: {current_count} images")
#     if needed <= 0:
#         print(f"✅ No augmentation needed.")
#         continue

#     print(f"📈 Augmenting {needed} image(s)...")

#     i = 0
#     while i < needed:
#         img_name = images[i % current_count]
#         img_path = os.path.join(class_path, img_name)

#         try:
#             img = load_img(img_path)
#             x = img_to_array(img)
#             x = x.reshape((1,) + x.shape)

#             for batch in datagen.flow(x, batch_size=1, save_to_dir=class_path,
#                                       save_prefix='aug', save_format='jpg'):
#                 i += 1
#                 if i >= needed:
#                     break
#         except Exception as e:
#             print(f"⚠️ Skipped corrupt: {img_path} ({e})")

# print("\n✅ Augmentation complete. All classes have at least 80 images.")
