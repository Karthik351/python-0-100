import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--service", required=True)
    parser.add_argument("--env", default="staging", choices=["staging", "production"])
    parser.add_argument("--dry-run", action="store_true")
    
    args = parser.parse_args()

    if args.dry_run:
        print(f"[DRY_RUN] Would deploy '{args.service}' to '{args.env}'")
    else:
        print(f"Deploying '{args.service}' to '{args.env}'...")
        print(f"Deployment of '{args.service}' complete!")

if __name__ == "__main__":
  main()