import matplotlib.pyplot as plt


def show_data(im, ans):
    plt.figure(figsize=(10, 4))

    for i in range(10):
        plt.subplot(2, 5, i + 1)
        plt.imshow(im[i].reshape(28,28), cmap='gray')
        plt.title(f"Цифра: {ans[i]}")
        plt.axis('off')
    
    plt.show()