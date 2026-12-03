/* Classify four-terminal affine edge sets by the exposed paths' pairing.
   The Python driver supplies a complete binary cycle space and a coset
   representative for each boundary. There is no search over physical paths. */
typedef unsigned long long uint64_t;
_Static_assert(sizeof(uint64_t) == 8, "This verifier requires 64-bit edge masks.");

#ifdef _WIN32
#define EXPORTED __declspec(dllexport)
#else
#define EXPORTED
#endif

static int follow(int v, uint64_t *used, const uint64_t *incident,
                  const int *sum_ends) {
    while (incident[v] & *used) {
        uint64_t options = incident[v] & *used;
        unsigned int edge = (unsigned int)__builtin_ctzll(options);
        *used ^= 1ULL << edge;
        v = sum_ends[edge] - v;
    }
    return v;
}

EXPORTED int classify(int a, int b, int c, int d, uint64_t origin,
                      const uint64_t *space, int size, const uint64_t *incident,
                      const int *sum_ends, uint64_t *spectra) {
    for (int i = 0; i < size; ++i) {
        uint64_t subset = origin ^ space[i];
        uint64_t left = subset;
        int first_end = follow(a, &left, incident, sum_ends);
        int pairing, second_start, expected_end;
        if (first_end == b) {
            pairing = 0; second_start = c; expected_end = d;
        } else if (first_end == c) {
            pairing = 1; second_start = b; expected_end = d;
        } else if (first_end == d) {
            pairing = 2; second_start = b; expected_end = c;
        } else {
            return 1;
        }
        if (follow(second_start, &left, incident, sum_ends) != expected_end) return 2;
        /* Every remaining edge lies on a separate cycle. */
        if (!left) spectra[pairing] |= 1ULL << __builtin_popcountll(subset);
    }
    return 0;
}
