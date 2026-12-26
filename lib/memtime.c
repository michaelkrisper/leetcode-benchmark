// memtime REPORT_FILE CMD [ARGS...]
// Runs CMD and writes "<peak_rss_kb> <wall_ns> <exit_code>" to REPORT_FILE.
// Needed because Python's subprocess spawns via vfork and Linux carries the
// parent's RSS high-water mark into the child's ru_maxrss across exec; this
// helper is tiny (~1 MB), so its own contribution is negligible.
#define _GNU_SOURCE
#include <spawn.h>
#include <stdio.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <time.h>

extern char **environ;

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: memtime REPORT_FILE CMD [ARGS...]\n");
        return 2;
    }
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);
    pid_t pid;
    int err = posix_spawnp(&pid, argv[2], NULL, NULL, argv + 2, environ);
    if (err) {
        fprintf(stderr, "memtime: cannot spawn %s (errno %d)\n", argv[2], err);
        return 127;
    }
    int status;
    struct rusage ru;
    if (wait4(pid, &status, 0, &ru) < 0) {
        perror("memtime: wait4");
        return 1;
    }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    long long ns = (t1.tv_sec - t0.tv_sec) * 1000000000LL + (t1.tv_nsec - t0.tv_nsec);
    int code = WIFEXITED(status) ? WEXITSTATUS(status) : 128 + WTERMSIG(status);
    FILE *f = fopen(argv[1], "w");
    if (!f) {
        perror(argv[1]);
        return 1;
    }
    fprintf(f, "%ld %lld %d\n", ru.ru_maxrss, ns, code);
    fclose(f);
    return code;
}
