from dataclasses import dataclass

@dataclass(frozen=True)
class Snapshot:
    project: str
    owner: str
    profile: str

def build_snapshot() -> Snapshot:
    return Snapshot("movie-queue-jd3c", "uoamfnwjx", "0030")

if __name__ == "__main__":
    snapshot = build_snapshot()
    print(f"{snapshot.project}: {snapshot.owner}")
