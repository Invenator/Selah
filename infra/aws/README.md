# The API on AWS

| File | What it is |
| --- | --- |
| `setup.yml` | Set up once per AWS account, by hand. Lets GitHub deploy without a stored AWS key, and emails you about abuse |
| `api.yml` | The server, its public HTTPS address, and the daily alert job. GitHub deploys it |

GitHub deploys whenever a merge to `main` changes the server. To deploy by hand: **Actions > deploy-api > Run workflow**, on `main`. Never change the function in the AWS console, except to stop it.

No address, key or account number goes in this repo. Reasons for all of this: [decision 0017](../../docs/decisions/0017-api-on-lambda.md).

## Set up an AWS account

1. In the AWS console, pick the region **US East (Ohio)** at the top right, and open **CloudFormation**. It must match `aws-region` in `.github/workflows/deploy-api.yml`, or the deploy is refused.
2. Choose **Create stack > With new resources**, then **Upload a template file**, and pick `infra/aws/setup.yml`.
3. Name the stack exactly `selah-setup`. Type the email for abuse alerts, and leave the other two boxes as they are.
4. Keep choosing **Next**. Tick the box about IAM resources, then **Submit**. Wait for `CREATE_COMPLETE`.
5. Open the email from AWS Notifications and choose **Confirm subscription**. No alerts arrive without this.
6. In the stack's **Outputs** tab, copy `DeployRoleArn`. In GitHub, go to **Settings > Secrets and variables > Actions > New repository secret** and save it as `AWS_DEPLOY_ROLE_ARN`.

The `DATABASE_URL` secret must be there too. It is the address of the database the server reads.

When `setup.yml` changes, open the `selah-setup` stack, choose **Update**, and upload the new file.

## The daily alert job

`selah-alerts` runs every 15 minutes and sends the 5:30 AM alert to the time zones where it has just turned 5:30, if that day has a devotional ([decision 0020](../../docs/decisions/0020-alert-job.md)).

It needs two things. Until both are there, the deploy leaves it out and says so. Once it is running, a deploy that is missing either one fails, so it is never deleted by accident. The deploy also runs it once, which checks that the key can sign in:

1. The GitHub Actions secret `FIREBASE_SERVICE_ACCOUNT`: the whole key file from **Firebase console > Project settings > Service accounts > Generate new private key**.
2. A `selah-setup` stack made from the current `setup.yml`. To update an older one: **CloudFormation > `selah-setup` > Update stack > Make a direct update > Replace existing template > Upload**, keep the values, tick the IAM box, **Submit**, and wait for `UPDATE_COMPLETE`.

Then run **Actions > deploy-api > Run workflow** on `main`, unless a merge has just deployed. AWS emails you if a run fails. The reason is in **CloudWatch > Log groups > `/aws/lambda/selah-alerts`**.

To stop the alerts: **Amazon EventBridge > Rules > `selah-alerts` > Disable**. The next deploy that changes the job may turn it on again.

To send one alert now, see `crates/api/README.md`.

## Find the server's address

In CloudFormation, open the `selah-api` stack and its **Outputs** tab. `ApiUrl` is the address. Then, from any folder:

```
curl <ApiUrl>health
```

It answers `{"status":"ok"}`. Deleting the `selah-api` stack or renaming the function gives a new address, and phones would lose the server until they get a new build.

## Too many requests

- **The cap:** at most 5 copies of the server run at once, about 50 requests a second. Anything above that gets a 429 answer. A new AWS account may be too small to allow a cap. Then the account's own limit is the cap, and the deploy says so.
- **The warning:** AWS emails you after more than 1,000 requests in an hour.
- **The off switch:** in the AWS console, open **Lambda > selah-api** and choose **Throttle**. Phones keep showing their saved devotionals. To turn it back on, go to **Configuration > Concurrency > Edit**, and set 5, or **Use unreserved account concurrency** if the deploy said there is no cap.
- **The last stop:** the account's monthly spend limit ([decision 0010](../../docs/decisions/0010-accounts.md)).
