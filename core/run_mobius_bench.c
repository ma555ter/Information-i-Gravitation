#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef struct {
    uint32_t phase;          // +0
    uint32_t mod_4;          // +4
    uint32_t direction;      // +8  (0=unpack, 1=archive)
    uint32_t entropy_arrow;  // +12 (0=forward, 1=backward)
    uint32_t next_unpack;    // +16
    uint32_t next_archive;   // +20
    uint32_t turns_to_close; // +24
    uint32_t closed;         // +28
} MobiusCell;

extern int step_cell(MobiusCell *cell);

int main(void) {
    FILE *f = fopen("db/mobius_cells_504.bin", "rb");
    if (!f) {
        perror("Failed to open db/mobius_cells_504.bin");
        return 1;
    }

    MobiusCell *cells = aligned_alloc(64, 504 * sizeof(MobiusCell));
    size_t read_cnt = fread(cells, sizeof(MobiusCell), 504, f);
    fclose(f);

    if (read_cnt != 504) {
        fprintf(stderr, "Expected 504 cells, got %zu\n", read_cnt);
        free(cells);
        return 1;
    }

    int closed_count = 0;
    for (int t = 0; t < 7; t++) {
        for (int i = 0; i < 504; i++) {
            if (step_cell(&cells[i]) == 1 && t == 6) {
                closed_count++;
            }
        }
    }

    printf("M504 Mobius Execution Complete: %d/504 cells closed after Z7 (7-step) orbit.\n", closed_count);
    printf("Sample Cell[0] final state -> phase=%u, mod_4=%u, dir=%u, entropy=%u, closed=%u\n",
           cells[0].phase, cells[0].mod_4, cells[0].direction, cells[0].entropy_arrow, cells[0].closed);

    free(cells);
    return (closed_count == 504) ? 0 : 1;
}
