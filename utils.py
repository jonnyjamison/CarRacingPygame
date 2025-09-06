import pygame

def scale_image(img, factor):
    # need to round as it needs to be integer
    size = round(img.get_width() * factor), round(img.get_height() * factor)
    return pygame.transform.scale(img, size)



def blit_rotate_center(win, image, top_left, angle):
    # Pygame not natively rotates images around their top left corner
    # so we need to create a new rectangle and blit that
    rotated_image = pygame.transform.rotate(image, angle)
    # we want to rotate the image without changing its center:
    new_rect = rotated_image.get_rect(center=image.get_rect(topleft=top_left).center)
    win.blit(rotated_image, new_rect.topleft)