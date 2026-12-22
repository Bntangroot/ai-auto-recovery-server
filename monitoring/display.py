import curses
from datetime import datetime

logs = []


def add_log(msg):

    timestamp = datetime.now().strftime(
        "%H:%M:%S"
    )

    logs.append(
        f"[{timestamp}] {msg}"
    )

    if len(logs) > 50:
        logs.pop(0)


def safe_addstr(
    stdscr,
    row,
    col,
    text,
    h,
    w
):
    """
    Tulis string aman.
    Hindari crash curses
    kalau terminal kecil.
    """

    if row >= h - 1 or row < 0:
        return

    try:

        text = str(text)

        if col < w - 1:
            text = text[
                :max(
                    w - col - 1,
                    0
                )
            ]

        stdscr.addstr(
            row,
            col,
            text
        )

    except curses.error:
        pass


def service_status(val):

    return (
        "OK"
        if val
        else "DOWN"
    )


def draw(
    stdscr,
    status
):

    stdscr.clear()

    h, w = stdscr.getmaxyx()

    row = 0


    safe_addstr(
        stdscr,
        row,
        0,
        "=" * (w - 1),
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        2,
        (
            "RESEARCH SERVER MONITOR"
            f" — "
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        ),
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        0,
        "=" * (w - 1),
        h,
        w
    )
    row += 2


    safe_addstr(
        stdscr,
        row,
        2,
        f"CPU       : "
        f"{status.get('cpu', 0):.1f}%",
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        2,
        f"RAM       : "
        f"{status.get('ram', 0):.1f}%",
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        2,
        f"Disk      : "
        f"{status.get('disk', 0)}%",
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        2,
        f"Latency   : "
        f"{status.get('latency', 0)} ms",
        h,
        w
    )
    row += 2


    safe_addstr(
        stdscr,
        row,
        2,
        f"Nginx     : "
        f"{service_status(status.get('nginx'))}",
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        2,
        f"SSH       : "
        f"{service_status(status.get('ssh'))}",
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        2,
        f"Database  : "
        f"{service_status(status.get('db'))}",
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        2,
        f"HTTP      : "
        f"{service_status(status.get('http'))} "
        f"({status.get('response_time', 0)} ms)",
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        2,
        f"SSH Port  : "
        f"{service_status(status.get('ssh_port'))}",
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        2,
        f"Internet  : "
        f"{service_status(status.get('internet'))}",
        h,
        w
    )
    row += 2


    severity = status.get(
        "severity",
        "NORMAL"
    )

    anomalies = status.get(
        "anomalies",
        []
    )

    confidence = status.get(
        "confidence",
        0
    )

    hypothesis = status.get(
        "hypothesis",
        "-"
    )

    safe_addstr(
        stdscr,
        row,
        2,
        f"Anomaly   : "
        f"{severity} "
        f"{anomalies}",
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        2,
        f"Hypothesis: "
        f"{hypothesis}",
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        2,
        f"Confidence: "
        f"{confidence}",
        h,
        w
    )
    row += 2


    safe_addstr(
        stdscr,
        row,
        0,
        "-" * (w - 1),
        h,
        w
    )
    row += 1

    safe_addstr(
        stdscr,
        row,
        2,
        "LIVE LOG",
        h,
        w
    )
    row += 1

    available_space = (
        h - row - 1
    )

    visible_logs = logs[
        -available_space:
    ]

    for line in visible_logs:

        if row >= h - 1:
            break

        safe_addstr(
            stdscr,
            row,
            2,
            line,
            h,
            w
        )

        row += 1

    stdscr.refresh()
