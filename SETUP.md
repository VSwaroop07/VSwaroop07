# Setup

## Publish
1. Create a **public** repository named exactly like your GitHub username. Tick "Add a README".
2. Upload `README.md`, `assets/` and `scripts/`, keeping the folder structure.
3. Make sure `.github/workflows/update-dashboard.yml` exists. File managers often hide `.github`,
   so if it is missing use **Add file → Create new file**, type that full path and paste the content.

With git instead:

    git clone https://github.com/USERNAME/USERNAME.git
    cd USERNAME
    # copy the unzipped files here, including .github
    git add .
    git commit -m "feat: SwaroopOps control plane profile"
    git push

## Start Infrastructure Pulse
1. **Actions** tab → *Update Infrastructure Pulse* → **Run workflow**.
2. If the push step fails with 403: Settings → Actions → General → Workflow permissions →
   *Read and write permissions*. A branch protection rule on the default branch can also block it.

No secrets or personal access token are needed. The workflow uses the built-in `GITHUB_TOKEN`
with `contents: write` only, and reads the username from the repository owner.

## Behaviour
- Runs daily (GitHub may delay scheduled runs) and on demand.
- If repository data cannot be read, the run fails and the previous SVG stays.
- If only the contribution data fails, those panels are left out of that render.
- "Last updated" changes only when the data changes.
- Contribution counts match what your public profile shows. If you enabled "private contributions"
  on your profile, they may be included as counts, with no repository details.
- Repository count includes public forks. Stars, languages and recent pushes exclude forks and this
  profile repository.
- GitHub can disable schedules in inactive public repositories; re-enable it in the Actions tab.

Local run: `GITHUB_TOKEN=... python3 scripts/generate_dashboard.py --user USERNAME`

## Replace these in README.md
| Placeholder | Value |
| --- | --- |
| `YOUR_SHC_REPO_URL` | SHC repository |
| `YOUR_FINOPS_REPO_URL` | FinOps repository |
| `YOUR_LINKEDIN_URL` | LinkedIn profile |
| `YOUR_GITHUB_URL` | GitHub profile |
| `YOUR_PORTFOLIO_URL` | SwaroopOps portfolio |
| `YOUR_RESUME_URL` | Resume link, or delete the line |

Each appears twice on its line (label and link). Replace both.

## Confirm before publishing
- Trainer dates: shown as "Jul 2025 → Present". Change it once your end date is fixed.
- SHC and FinOps: if they were team projects, add a line saying what you personally built.
- Metrics: put the dataset and method in each project README so you can defend the numbers.
- MIT Polytechnic: add the city if you like.
