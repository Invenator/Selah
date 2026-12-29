# 0017. How the API gets onto AWS

Date: 2026-12-29. Status: PROPOSED, accepted when its pull request is merged. Plan: `openspec/changes/add-devotional-server/` (task 4.1). How to use it: [infra/aws/README.md](../../infra/aws/README.md).

**Decision:** GitHub Actions builds the API and deploys it to AWS Lambda in Ohio (`us-east-2`), from two CloudFormation templates in `infra/aws/`.

| Decision | Why | Turned down | Who decided |
| --- | --- | --- | --- |
| Lambda's own web address (function URL) | Free, HTTPS, nothing else to run | API Gateway: better rate limits, but one more service and a cost per request | Greatness, on Claude's advice |
| AWS in Ohio, while Neon stays in N. Virginia | AWS assigned our project to Ohio and blocks other regions. The extra distance should add about 0.1 seconds to a sync (an estimate), and phones sync in the background | Turning on AWS's advanced features to unlock N. Virginia: it can't be undone. A new Neon project in Ohio: more setup for little gain | Greatness, on Claude's advice |
| CloudFormation templates | Reviewed like code, and work again in a church account | Console clicks; a script of AWS commands | Greatness, on Claude's advice |
| Deploy on every merge to `main` that changes the server, plus a manual button | The live server always matches `main` | Manual only | Greatness, on Claude's advice |
| Migrations are not run by the deploy yet | They need the encrypted Neon connection, which isn't built | Running them on each deploy | Greatness, on Claude's advice |
| GitHub signs in to AWS with OIDC, from `main` only | No AWS key is stored anywhere, and the access expires within the hour | A long-lived access key | Greatness |
| At most 5 copies of the server at once | About 50 requests a second, far more than the beta needs | No cap; 2 copies, which could refuse phones that sync together | Greatness asked for a cap, Claude chose 5 |
| An email after 1,000 requests in an hour, and a manual off switch | The cap slows abuse but doesn't stop it | Turning the server off automatically: a stranger could then switch it off on purpose | Claude |
| The build job has no AWS access. A second job deploys | The build runs code from our dependencies | One job for both | Claude |
| Built with `musl` on GitHub's ARM machines | One self-contained file and no extra build tool. ARM is cheaper on Lambda | `cargo-lambda` | Claude |
| `DATABASE_URL` is a setting on the function | Simple, and only people in the AWS account can see it | AWS Secrets Manager, which costs money per secret | Claude |
| The address is hidden in GitHub's public log | Strangers don't find it before the apps ship. It is not a secret after that | Printing it | Claude |

**Good to know:**

- The cap doesn't promise a price. The monthly spend limit does, but reaching it pauses the whole AWS project, including the alert job later.
- Look at rate limits again before a public launch.
- GitHub gives this repo's OIDC identity with ID numbers in it (`repo:Invenator@…/Selah@…`). They are public GitHub IDs, not AWS account numbers. If the repo moves to another owner, change `GitHubSubject` in the `selah-setup` stack.
