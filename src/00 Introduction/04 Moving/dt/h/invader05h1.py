from statistics import fmean, median

import pygame
import pygame.time

import config as cfg


def main():
    pygame.init()
    window = pygame.Window(size=cfg.WINDOW.size, title="Movement", position=(10, 50))
    screen = window.get_surface()
    clock = pygame.time.Clock()

    defender_image = pygame.image.load(cfg.imagepath("defender01.png")).convert_alpha()
    defender_image = pygame.transform.scale(defender_image, (30, 30))
    defender_rect = pygame.FRect(defender_image.get_rect())
    result = {}
    for fps in range(10, 610, 10):
        cfg.FPS = fps
        cfg.DELTATIME = 1.0 / cfg.FPS
        messures = []
        for index in range(10):
            defender_rect.centerx = cfg.WINDOW.centerx
            defender_rect.bottom = cfg.WINDOW.bottom - 5
            defender_speed = 600
            defender_direction_v = -1

            clock.tick(cfg.FPS)
            start_time = pygame.time.get_ticks() 
            running = True
            while running:
                if pygame.time.get_ticks() > start_time + cfg.LIMIT:
                    defender_speed = 0
                    break
                # Events
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False

                # Update
                defender_rect.top += defender_direction_v * defender_speed * cfg.DELTATIME
                if defender_rect.bottom >= cfg.WINDOW.bottom or defender_rect.top <= 0:
                    defender_direction_v *= -1

                # Draw
                screen.fill("white")
                pygame.draw.line(screen, "red", (0, 315), (cfg.WINDOW.width, 315), 2)
                screen.blit(defender_image, defender_rect)
                window.flip()
                cfg.DELTATIME = clock.tick(cfg.FPS) / 1000.0
            messures.append(defender_rect.top)
            if fps in (10, 30, 60, 120, 240, 300, 600):
                pygame.image.save(screen, f"fps_05h_{cfg.FPS:03d}_{index:02d}.png")
        avg = fmean(messures)  
        med = median(messures) 
        mad = 0.0  
        for val in messures:
            mad += abs(val - 315)
        mad /= len(messures)
        messures.append(avg)
        messures.append(med)
        messures.append(mad)
        result[cfg.FPS] = messures
    with open("result_05h.txt", "w") as f:
        for key in result:
            f.write(f"{key}")
            f.writelines(f" {result[key][i]}" for i in range(len(result[key])))
            f.write("\n")
    print(result)
    pygame.quit()


if __name__ == "__main__":
    main()
