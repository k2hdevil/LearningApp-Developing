# Module 5: Getting Started with Storage

## Developing on AWS

---

## Contents

1. [Module Overview](#1-module-overview)
2. [Storage Types in the AWS Cloud](#2-storage-types-in-the-aws-cloud)
3. [Amazon S3 Core Concepts](#3-amazon-s3-core-concepts)
4. [Data Protection and Access Control](#4-data-protection-and-access-control)
5. [S3 Service Endpoints](#5-s3-service-endpoints)
6. [Using Amazon S3 with the AWS CLI](#6-using-amazon-s3-with-the-aws-cli)
7. [Using Amazon S3 with the AWS SDKs](#7-using-amazon-s3-with-the-aws-sdks)
8. [Changes from the Courseware](#8-changes-from-the-courseware)

> **Notation**
>
> - 🆕 Material the class did not cover, added after verifying it against official AWS documentation.
> - 🔄 Material that has changed since the class and has been corrected here. See [Section 8](#8-changes-from-the-courseware) for what changed and how.
> - Example access key IDs have **characters 5 through 8 replaced with `#`**, as in `AKIA####ODNN7EXAMPLE`. This keeps credential scanners from mistaking them for real keys.
> - Verified on: December 22, 2026. Documentation may change after this date, so check the linked sources before relying on this for exams or production work.

---

## 1. Module Overview

This module covers Amazon S3 and its core building blocks. It places S3 among the AWS storage types, then moves through S3's core concepts (buckets, objects, keys, storage classes), data protection and access control, and configuring a development environment for working with S3 using the AWS SDKs and the AWS CLI.

### What This Module Lets You Do

- Describe the core concepts of Amazon Simple Storage Service (Amazon S3)
- List the options for protecting data with Amazon S3
- Define the SDK dependencies in your code
- Describe how to connect to the Amazon S3 service
- Describe request and response objects

Using storage programmatically and deploying a static website are covered next, in module 6.

---

## 2. Storage Types in the AWS Cloud

AWS storage solutions consist of a portfolio of services for storing, accessing, managing, and analyzing data.

| Type | How data is organized | Access | Representative service |
|---|---|---|---|
| **Block storage** | Raw storage. An array of unrelated blocks. The host file system places data on the disk | Block device | Amazon EBS |
| **File storage** | A file system manages the data blocks. The native file system places data on the disk | File system mount | Amazon EFS, Amazon FSx |
| **Object storage** | Virtual containers that encapsulate data, data attributes, metadata, and an object ID | API | Amazon S3 |

- Block storage analogues: hard disks, storage area networks (SAN), storage arrays
- File storage analogues: network attached storage (NAS) appliances, Windows file servers
- Object storage analogues: Ceph, OpenStack Swift

Amazon EBS volume types: general purpose SSD, provisioned IOPS SSD, throughput optimized HDD, cold HDD

> — Source: [Amazon EBS volume types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html), [AWS Overview: Storage](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/storage-services.html)

### 2.1 Amazon S3 Storage Classes

Every object has a storage class associated with it. If you do not specify one, **S3 Standard** is applied. All classes except Reduced Redundancy Storage (`REDUCED_REDUNDANCY`, not recommended, see below) are designed for 99.999999999% durability (`REDUCED_REDUNDANCY` is designed for 99.99%), but **availability and the number of Availability Zones differ by class.**

| Storage class | Designed for | Availability (designed for) | AZs | Min storage duration | Min billable size |
|---|---|---|---|---|---|
| S3 Standard (`STANDARD`) | Frequently accessed data (more than once a month), millisecond access | 99.99% | ≥3 | None | None |
| S3 Intelligent-Tiering (`INTELLIGENT_TIERING`) | Unknown, changing, or unpredictable access patterns | 99.9% | ≥3 | None | None |
| S3 Standard-IA (`STANDARD_IA`) | Long-lived, infrequently accessed data (once a month), millisecond access | 99.9% | ≥3 | 30 days | 128 KB |
| S3 One Zone-IA (`ONEZONE_IA`) | Recreatable, infrequently accessed data | 99.5% | 1 | 30 days | 128 KB |
| 🆕 S3 Express One Zone (`EXPRESS_ONEZONE`) | Latency-sensitive applications, single-digit millisecond access within one AZ | 99.95% | 1 | None | None |
| 🆕 S3 Glacier Instant Retrieval (`GLACIER_IR`) | Archive data accessed once a quarter, millisecond access | 99.9% | ≥3 | 90 days | 128 KB |
| S3 Glacier Flexible Retrieval (`GLACIER`) | Archive data accessed once a year, retrieval in minutes to hours | 99.99% (after restore) | ≥3 | 90 days | — |
| S3 Glacier Deep Archive (`DEEP_ARCHIVE`) | Archive data accessed less than once a year, retrieval in hours | 99.99% (after restore) | ≥3 | 180 days | — |

- S3 Express One Zone is a storage class used exclusively by **directory buckets**.
- Reduced Redundancy Storage (`REDUCED_REDUNDANCY`) also exists, but AWS **recommends not using it**. S3 Standard is more cost-effective.
- S3 Standard-IA and S3 One Zone-IA charge for 128 KB even for smaller objects, and deleting or transitioning before 30 days incurs a pro-rated charge for the remainder.
- S3 Intelligent-Tiering does not monitor objects smaller than 128 KB; they always stay in the Frequent Access tier.

> — Source: [Understanding and managing Amazon S3 storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html)

---

## 3. Amazon S3 Core Concepts

### 3.1 Amazon S3 Overview

Amazon S3 provides developers and IT teams with secure, durable, and scalable object storage.

| Characteristic | Detail |
|---|---|
| Durability | Designed for 99.999999999% |
| Availability | Varies by storage class (see [Section 2.1](#21-amazon-s3-storage-classes)) 🆕 |
| Scalability | Virtually unlimited storage capacity, batch operations |
| Performance | Parallel requests, transfer acceleration, multipart upload, **strong read-after-write consistency** 🆕 |
| Manageability | REST API, AWS SDKs, prefixes and tags, event notifications, storage classes, lifecycle management |
| Security | Block Public Access, **default encryption (SSE-S3 applied automatically)** 🆕, fine-grained control, compliance, protection at rest and in transit |

Use cases: content storage and distribution, static website hosting, backup and archiving, big data analytics, disaster recovery

> — Source: [What is Amazon S3?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html), [Using Amazon S3 in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3.html)

### 3.2 Data Consistency Model 🆕

Amazon S3 provides strong consistency.

| Target | Consistency |
|---|---|
| Object `PUT` (new objects and overwrites), `DELETE` | **Strong read-after-write consistency** (all AWS Regions) |
| Reads of S3 Select, ACLs, object tags, object metadata (`HEAD`) | Strongly consistent |
| Updates to a single key | Atomic. A concurrent `PUT` and `GET` returns either the old or the new data, never partial or corrupt data |
| Bucket configuration | **Eventually consistent** |

What strong consistency means in practice:

- A process writes a new object and immediately lists keys in the bucket. The new object appears in the list.
- A process replaces an existing object and immediately reads it. Amazon S3 returns the new data.
- A process deletes an object and immediately reads it. No data is returned, and the object does not appear in a listing.

Things to watch out for:

- S3 **does not support object locking for concurrent writers.** If two `PUT` requests target the same key simultaneously, the request with the latest timestamp wins (last-writer-wins). If that is a problem, you must build a locking mechanism into your application, or use [conditional requests](#38-conditional-requests).
- Updates are key-based. There is no way to make atomic updates across keys.
- If you delete a bucket and immediately list all buckets, the deleted bucket might still appear.
- When you enable versioning on a bucket for the first time, propagation takes some time. AWS recommends waiting **15 minutes** before issuing write operations on objects in the bucket.

> — Source: [Amazon S3 data consistency model](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)

### 3.3 Amazon S3 Components

#### Object elements

| Element | Description |
|---|---|
| Key | A unique identifier, similar to a combination of path and file name. One way to reference an object |
| Data | The stored file. Any format: text, video, images, binary |
| Metadata | System metadata such as creation date, version ID, and size, or user-defined metadata |

#### S3 buckets

- A Regional resource, though bucket names live in a global namespace.
- A **flat structure** for storing data (no directory hierarchy)
- Objects are stored with unique key values
- After you create a bucket, you **cannot change its name or Region.**

When hosting a website in a bucket, it is a good idea to name the bucket the same as your domain name. You can then use DNS resolution through your domain provider (for example, Amazon Route 53) to map an alias to the actual bucket name.

#### Scope of bucket name uniqueness 🆕

The uniqueness scope of a bucket name is a **partition**. A bucket name must be unique across all AWS accounts in all Regions within a partition. AWS currently has four partitions.

| Partition | Scope |
|---|---|
| `aws` | Standard Regions |
| `aws-cn` | China Regions |
| `aws-us-gov` | AWS GovCloud (US) |
| 🆕 `aws-eusc` | European Sovereign Cloud |

When you delete a bucket from the global namespace, that name might become available again. At that point **another AWS account in the same partition can create a bucket with the same name and could therefore receive requests intended for the deleted bucket.** To prevent this, do not delete the bucket. Empty it of objects and keep it instead.

#### 🆕 Account regional namespace

The account regional namespace is a reserved subdivision of the global bucket namespace that **only your account** can create general purpose buckets in. Use it when you want bucket name ownership pinned to your account. AWS recommends creating buckets in this namespace.

- Names end with the `-an` suffix. For example: `amzn-s3-demo-bucket-012345678910-us-west-2-an`
- In the REST API you specify it with the `x-amz-bucket-namespace: account-regional` header.
- You can create buckets in this namespace in all AWS Regions except Middle East (Bahrain) and Middle East (UAE).

> — Source: [Namespaces for general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/gpbucketnamespaces.html), [CreateBucket API](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)

#### Bucket naming rules 🔄

The naming rules for general purpose bucket names are as follows. Besides lowercase letters, numbers, and hyphens, **periods (.) are also allowed.**

- Between 3 and 63 characters long
- Only lowercase letters, numbers, periods (`.`), and hyphens (`-`)
- Must begin and end with a letter or number
- Must not contain two adjacent periods (`..`)
- Must not be formatted as an IP address (for example, `192.168.5.4`)
- Prohibited prefixes: `xn--`, `sthree-`, `amzn-s3-demo-`
- Reserved suffixes: `-s3alias` (access point aliases), `--ol-s3` (Object Lambda Access Points), `.mrap` (Multi-Region Access Points), `--x-s3` (directory buckets), `--table-s3` (S3 Tables buckets), `-an` (account regional namespace)
- Buckets used with Transfer Acceleration cannot have periods in their names
- Do not include sensitive information in the bucket name (it is visible in URLs that point to objects)

Names that contain periods are valid, but the documentation **does not recommend them for uses other than static website hosting.** An SSL wildcard certificate does not match bucket names containing periods, which can cause authentication errors over HTTPS, and such buckets cannot be used with Transfer Acceleration.

> — Source: [General purpose bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html), [Virtual hosting of general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/VirtualHosting.html)

#### Virtual-hosted-style URL structure

```text
https://notes-bucket.s3.us-west-2.amazonaws.com/awsservice/notes.txt
        └─────┬─────┘                          └────┬────┘ └───┬───┘
        S3 bucket name                           prefix      name
                                                 └──────┬──────┘
                                                       key
```

### 3.4 Organizing and Finding Objects with Prefixes and Delimiters

An S3 bucket is object storage, so it has no directory structure. To create a logical structure, use prefixes and delimiters.

- A **prefix** is similar to a directory name. You can group objects by prefix.
- A **delimiter** is a string such as `/` or `_` that gives you additional control when navigating the object hierarchy.

Organizing keys with prefixes and delimiters lets you retrieve a subset of keys matching specific criteria. This is one of the mechanisms an application uses to categorize and index data, and prefixes and delimiters are also used to fine-tune security settings.

#### Example: bucket `notes-bucket`

All keys stored in the bucket:

```text
dev/awsservice/dynamodb/notes.txt
dev/awsservice/polly/sam.mp3
dev/awsservice/polly/john.mp3
dev/awsservice/summary.txt
readMe.txt
```

| Query | Result |
|---|---|
| Prefix `dev/` | `dev/awsservice/summary.txt`<br>`dev/awsservice/dynamodb/notes.txt`<br>`dev/awsservice/polly/sam.mp3`<br>`dev/awsservice/polly/john.mp3` |
| Prefix `dev/awsservice/` + delimiter `/` | `dev/awsservice/summary.txt`<br>`dev/awsservice/dynamodb/` (common prefix)<br>`dev/awsservice/polly/` (common prefix) |

In the second case, `dev/awsservice/summary.txt` is returned as a key because it contains the prefix `dev/awsservice/` and does not contain the delimiter `/` after that prefix. The rest are grouped and returned as a list of common prefixes.

> — Source: [Organizing objects using prefixes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-prefixes.html)

### 3.5 Amazon S3 Event Notifications

You can receive notifications when specific events occur in an S3 bucket. The publishing destinations are:

| Destination | Behavior |
|---|---|
| Amazon SNS topic | Publishes a message |
| Amazon SQS queue | Publishes a message |
| AWS Lambda function | Invokes the function |
| Amazon EventBridge | Sends the event to an event bus |

The event types that can be published to SQS, SNS, and Lambda are as follows. Beyond object created, removed, restored, and replicated, there are multipart upload, lifecycle, tagging, ACL, and retention types.

| Event type | Description |
|---|---|
| `s3:TestEvent` | Published when a notification is enabled, to confirm the destination exists and the bucket owner has permission to publish to it |
| `s3:ObjectCreated:*`<br>`:Put` `:Post` `:Copy` `:CompleteMultipartUpload` | Object creation. You can be notified only for a specific API, or use `*` for all |
| 🆕 `s3:MultipartUpload:*`<br>`:PartUploaded` `:PartCopied` `:Aborted` | A part of a multipart upload uploaded successfully, a part copied, or an upload aborted |
| `s3:ObjectRemoved:*`<br>`:Delete` `:DeleteMarkerCreated` | Object removal. Deletion or permanent deletion of a versioned object (`:Delete`), or delete marker creation (`:DeleteMarkerCreated`) |
| `s3:ObjectRestore:*`<br>`:Post` `:Completed` `:Delete` | Restore initiation and completion from the S3 Glacier Flexible Retrieval and S3 Glacier Deep Archive storage classes and the S3 Intelligent-Tiering Archive Access and Deep Archive Access tiers, plus expiration of the restored copy |
| `s3:ReducedRedundancyLostObject` | Amazon S3 detected the loss of an RRS class object |
| `s3:Replication:*` (4 types) | Replication failure, exceeding the 15-minute S3 RTC threshold, replication after the threshold, and replication metrics no longer tracked |
| 🆕 `s3:LifecycleExpiration:*`<br>`:Delete` `:DeleteMarkerCreated` | Object deletion by an S3 Lifecycle configuration |
| 🆕 `s3:LifecycleTransition` | Storage class transition by an S3 Lifecycle configuration |
| 🆕 `s3:IntelligentTiering` | An Intelligent-Tiering object moved to the Archive Access or Deep Archive Access tier |
| 🆕 `s3:ObjectTagging:*`<br>`:Put` `:Delete` | Object tag added, updated, or removed |
| 🆕 `s3:ObjectAnnotation:*`<br>`:Put` `:Delete` | Object annotation created, updated, or deleted |
| 🆕 `s3:ObjectAcl:Put` | An object ACL was PUT or an existing ACL changed (no event if the request results in no change) |
| 🆕 `s3:ObjectRetention:Put` | A retention configuration was set on an object with `PutObjectRetention`. Includes setting fixed or variable retention, releasing an event hold, modifying the event hold duration, and changing the retain-until date |

Note: `ObjectRemoved` events **do not alert you for automatic deletes from lifecycle configurations or from failed operations.** If you need to detect lifecycle deletions, use `s3:LifecycleExpiration:*`.

> — Source: [Supported event types for SQS, SNS, and Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html)

### 3.6 Object Tags

Tags are key-value pairs attached as metadata to AWS resources. You can add them to new objects when you upload them or to existing objects. An object can have up to 10 tags; keys can be up to 128 characters and values up to 256 characters, and both are case sensitive.

| Use case | Description |
|---|---|
| Object grouping | Tag resources with business, compliance, or project identifiers |
| Cost allocation | Use cost-center-specific tags for billing, then generate AWS tag-based reports to see actual cost per cost center |
| Automation | Mark resources for specific automated procedures such as backup or replication |
| Access control | Restrict access using tags as conditions |
| Operational support and monitoring | Identify critical systems |

🆕 You can also apply tags to a bucket at creation time. General purpose buckets require the `s3:TagResource` permission, and tag-based conditions (`aws:ResourceTag`, `s3:BucketTag`) apply only after ABAC is enabled on the bucket.

> — Source: [Tagging your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html), [CreateBucket API](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html), [AWS tagging best practices](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html)

### 3.7 Default Encryption 🆕

Default encryption is **applied automatically.**

- Amazon S3 applies server-side encryption with Amazon S3 managed keys (SSE-S3) as the base level of encryption for every bucket.
- **Starting January 5, 2023**, all new object uploads to Amazon S3 are automatically encrypted at no additional cost and with no impact on performance.
- The algorithm is 256-bit AES (AES-256).
- It is applied automatically to all new buckets and to any existing bucket that does not already have default encryption configured.
- There is no change to existing buckets that already have SSE-S3 or SSE-KMS configured.
- **Note**: objects that were already in an existing unencrypted bucket are not automatically encrypted.

You can view encryption status in CloudTrail logs (`"SSEApplied":"Default_SSE_S3"`), S3 Inventory, S3 Storage Lens, the Amazon S3 console, and as a response header in the AWS CLI and SDKs.

> — Source: [Default encryption FAQ](https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-encryption-faq.html)

### 3.8 🆕 Conditional Requests

You can add preconditions to S3 operations so that the operation fails if the condition is not met. This addresses the last-writer-wins problem from [Section 3.2](#32-data-consistency-model) without writing application-level locking.

| Category | APIs | Purpose |
|---|---|---|
| Conditional reads | `GET`, `HEAD`, `COPY` | Return or copy an object based on its ETag or last modified date. Limit an operation to objects updated since a date, or to a specific ETag |
| Conditional writes | `PutObject`, `CompleteMultipartUpload`, `CopyObject` | Ensure no existing object has the same key name (preventing overwrites), or check that an object's ETag is unchanged before updating it |
| Conditional deletes | `DeleteObject`, `DeleteObjects` | Evaluate whether the object exists or is unchanged before deleting. Supported for both general purpose and directory buckets |

There is **no additional charge** for conditional reads, writes, or deletes. You are charged existing rates for the applicable requests, including failed requests.

> — Source: [Add preconditions to S3 operations with conditional requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-requests.html)

---

## 4. Data Protection and Access Control

### 4.1 Object Versioning

- An object's version ID is part of the system-defined metadata.
- Versioning is **disabled by default** on an S3 bucket.
- An object stored before you set the bucket's versioning state has a version ID of `null`.
- When versioning is enabled, each version of an object has a unique version ID.
- Example version ID: `3/L4kqtJlcpXroDTDmJ+rmSpXd3dIbrHY+MTRCxf3vjVBH40Nr8X8gdRQBpUMLUo`
- To prevent data from being changed, overwritten, or deleted, configure **Amazon S3 Object Lock**.

After enabling versioning for the first time, propagation takes time, so AWS recommends waiting 15 minutes before issuing object write operations (see [Section 3.2](#32-data-consistency-model)).

> — Source: [Retaining multiple versions of objects with S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html), [What is Amazon S3?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)

### 4.2 Deleting Object Versions

| Request | Behavior |
|---|---|
| `DELETE` | Inserts a **delete marker** in the bucket and sets it as the current version of the object. Previous versions remain |
| `DELETE Object versionId` | **Permanently deletes** the specified object version |

```http
DELETE /photo.gif?versionId=121212 HTTP/1.1
Host: bucket.s3.amazonaws.com
Date: Wed, 26 Oct 2021 17:50:00 GMT
Authorization: AWS AKIA####ODNN7EXAMPLE:xQE0diMbLRepdf3YB+FIEXAMPLE=
Content-Type: text/plain
Content-Length: 0
```

> **Note**: the `Authorization: AWS AccessKeyId:Signature` form in the example above is Signature Version 2. In most AWS Regions Amazon S3 supports only Signature Version 4, and only some of the older Regions support both Signature Version 2 and 4. Signature Version 2 is being turned off (deprecated), and the documentation does not state an end date. The AWS SDKs use Signature Version 4 by default in all Regions.

> — Source: [Deleting object versions from a versioning-enabled bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.html), [Specifying the Signature Version in request authentication](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/specify-signature-version.html), [Signing and authenticating REST requests (AWS signature version 2)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTAuthentication.html)

### 4.3 Access Control

By default, S3 bucket settings block public access to the bucket and its objects, meaning only the resource owner can access them. **Block Public Access settings override bucket policies and object permissions.**

Amazon S3 supports both identity-based and resource-based access control.

| Mechanism | Type | Attached to | Description |
|---|---|---|---|
| IAM policy | Identity-based | IAM users, groups, roles | Defines the access an identity has to buckets and objects |
| Bucket policy | Resource-based | S3 bucket | Specifies access to the bucket and its contents. Supports cross-account access and condition-based allow/deny |
| ACL | Resource-based (legacy) | S3 bucket or object | Defines the access type granted to AWS accounts or groups. **Disabled by default on new buckets** 🆕 |

Recommendation: manage access control with **IAM policies and S3 bucket policies**.

> — Source: [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html), [What is Amazon S3?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html), [Bucket policies for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-policies.html)

### 4.4 S3 Object Ownership and ACLs Disabled by Default 🆕

The default setting disables ACLs.

S3 Object Ownership is a **bucket-level setting** that controls ownership of uploaded objects and enables or disables ACLs.

| Setting | ACLs | Applies to | Object ownership |
|---|---|---|---|
| **Bucket owner enforced — default** | Disabled | All new and existing objects | The bucket owner owns every object and has full control. Access is evaluated by policies only |
| Bucket owner preferred | Enabled | — | The bucket owner owns new objects that other accounts write with the `bucket-owner-full-control` canned ACL |
| Object writer | Enabled | — | The AWS account that uploads an object owns it and can grant others access through ACLs |

Behavior after ACLs are disabled:

- Requests to set or update ACLs **fail**. Requests to read ACLs are supported.
- Only `PUT` requests that do not specify an ACL, or that specify the `bucket-owner-full-control` canned ACL, are accepted.
- `PUT` requests containing other ACLs (for example, custom grants to specific accounts) fail with **HTTP 400 `AccessControlListNotSupported`**.
- For existing buckets you can re-enable ACLs at any time after disabling them, and the preexisting ACLs are restored.

AWS recommendation: **keep ACLs disabled except where you must control access for each object individually.** The documentation states that a majority of S3 use cases no longer require ACLs.

> — Source: [Controlling ownership of objects and disabling ACLs for your bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html)

### 4.5 Example: S3 Bucket Policy

A bucket policy that grants read-only permission to anonymous users.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:GetObjectVersion"
      ],
      "Resource": "arn:aws:s3:::notes-bucket/*",
      "Principal": "*"
    }
  ]
}
```

> **Caution**: this policy exposes the bucket contents to the internet. Before applying it, confirm how it interacts with your Block Public Access settings. A static website that needs HTTPS can use AWS Amplify Hosting or Amazon CloudFront instead of an S3 website endpoint (see [Section 5.3](#53-website-endpoints)).

Key elements of a bucket policy:

| Element | Description |
|---|---|
| `Version` | The IAM policy language version the policy conforms to. Always include it and set it to `2012-10-17`; otherwise features such as policy variables are unavailable |
| `Resource` | The ARN of the resource to allow or deny permissions on |
| `Action` | The actions allowed or denied on each resource |
| `Effect` | `Allow` or `Deny` |
| `Condition` | (Optional) Conditions that must be true for the policy to apply |
| `Principal` | Who the policy applies to |

You can add a policy to a bucket to grant another AWS account or IAM user access to that bucket and the objects in it. The permissions in a bucket policy apply to objects that the bucket owner owns, and do not apply to objects owned by other AWS accounts.

> — Source: [Bucket policies for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-policies.html), [IAM JSON policy elements: Version](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_version.html)

### 4.6 Amazon S3 Access Points 🔄

Amazon S3 access points are named network endpoints that are **attached to** a data source.

🆕 An access point can attach to targets other than buckets.

| Attachment target |
|---|
| Amazon S3 bucket |
| Amazon FSx for NetApp ONTAP volume |
| Amazon FSx for OpenZFS volume |
| Amazon S3 recovery point in AWS Backup (bucket contents at a point in time) |

How they work:

- Each access point has distinct permissions and network controls that S3 applies to any request made through it.
- The access point policy controls use by resource, user, or other conditions. When attached to a bucket, it **works in conjunction with the underlying bucket policy.**
- You can configure an access point to accept requests only from a VPC, restricting data access to a private network.
- You can configure custom Block Public Access settings per access point.

🆕 Limitation: you can only use access points to perform **object operations** such as `GetObject` and `PutObject`. You cannot use them for other S3 operations such as deleting buckets or creating S3 Replication configurations.

| Use case | Description |
|---|---|
| Distributed teams | Each group gets its own access point with tailored permissions |
| Data lakes | Fine-grained control for teams accessing the data lake |
| Cross-account data exchange | Grant object access to external users or users in other accounts |
| Centralized control | Manage storage with a single set of policies even with many access points |

Configuration example:

| Access point | Accessible data |
|---|---|
| `support` | `/support/object1`, `/support/object2`, … |
| `developers` | `/developers/object1`, `/developers/object2`, … |
| `qa` | `/qa/object1`, `/qa/object2`, … |

> — Source: [Managing access to shared datasets with access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html)

---

## 5. S3 Service Endpoints

A service endpoint is the URL of the entry point for an AWS service. You use it when connecting to Amazon S3 programmatically.

### 5.1 Virtual-Hosted-Style URLs

```text
https://bucket-name.s3.region-code.amazonaws.com/key-name
```

For example: `https://amzn-s3-demo-bucket1.s3.us-west-2.amazonaws.com/puppy.png`

The bucket name becomes part of the domain name. By naming your bucket after your registered domain name and making that name a DNS alias, you can fully customize the URL, for example `http://my.bucket-name.com/`. You can also publish to the "root directory" of the bucket, which matters for applications that expect files such as `favicon.ico`, `robots.txt`, and `crossdomain.xml` in that standard location.

> **Caution**: bucket names that contain periods (.) do not match an SSL wildcard certificate. See [Section 3.3](#33-amazon-s3-components) for details.

> — Source: [Virtual hosting of general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/VirtualHosting.html)

### 5.2 Path-Style URLs 🔄

```text
https://s3.region-code.amazonaws.com/bucket-name/key-name
```

Path-style URLs are currently supported in all AWS Regions alongside virtual-hosted style. An update on September 23, 2020 **delayed the deprecation**, and the documentation does not state a new schedule.

When hosting website content that will be accessed from a web browser, avoid path-style URLs because they might interfere with the browser same-origin security model. Use S3 website endpoints or a CloudFront distribution instead.

The body of the AWS News Blog post explains that the AWS SDKs already use virtual-hosted-style references unless the bucket name contains a period (`.`). The post carries a September 23, 2020 update announcing the delayed deprecation. Do not force path-style with a setting such as `addressing_style = path`; use the SDK default.

> — Source: [Virtual hosting of general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/VirtualHosting.html), [Amazon S3 Path Deprecation Plan – The Rest of the Story](https://aws.amazon.com/blogs/aws/amazon-s3-path-deprecation-plan-the-rest-of-the-story/)

### 5.3 Website Endpoints

When you configure a bucket as a static website, the site is served from the Region-specific website endpoint. This endpoint is **different from the endpoint you send REST API requests to.**

Depending on your Region, the website endpoint follows one of two formats.

| Format | Notation |
|---|---|
| `s3-website` dash (-) Region | `http://bucket-name.s3-website-Region.amazonaws.com` |
| `s3-website` dot (.) Region | `http://bucket-name.s3-website.Region.amazonaws.com` |

🆕 Important limitations:

- S3 website endpoints **do not support HTTPS and do not support access points.** If you need HTTPS, use one of the following:
  - (Recommended) **AWS Amplify Hosting** — a fully managed service that deploys static content stored in S3 to a CloudFront-powered CDN and generates a public HTTPS URL
  - **Amazon CloudFront** — serves a static website hosted on Amazon S3. For HTTPS with a custom domain, configure it with Route 53
- To make the website public, your content must be publicly readable.
- **Requester Pays buckets do not allow access through a website endpoint** and return 403 Access Denied.
- For added security, S3 website endpoint domains are registered in the [Public Suffix List](https://publicsuffix.org/). If you ever need to set sensitive cookies, use cookies with a `__Host-` prefix to help defend against CSRF.

> — Source: [Website endpoints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteEndpoints.html)

### 5.4 Additional Endpoint Formats

| Type | Notation |
|---|---|
| S3 dual-stack endpoint (IPv4 and IPv6) | `https://bucket-name.s3.dualstack.Region.amazonaws.com` |
| S3 access point | `https://AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com` |

The AWS SDKs and AWS CLI automatically determine the default endpoint based on the selected service and specified Region. You can also specify an alternate endpoint, such as an endpoint inside an Amazon VPC.

Some tools use a different syntax to address a bucket, for example `s3://bucket-name/key`.

> — Source: [Using Amazon S3 dual-stack endpoints](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/dual-stack-endpoints.html), [Referencing access points with ARNs, access point aliases, or virtual-hosted–style URIs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-naming.html)

---

## 6. Using Amazon S3 with the AWS CLI

The AWS CLI has two sets of commands for Amazon S3.

| Aspect | High-level (`aws s3`) | Low-level (`aws s3api`) |
|---|---|---|
| Nature | A user-friendly interface | Maps one-to-one to the Amazon S3 API |
| Characteristics | Simplifies common operations with an intuitive command structure. Abstracts underlying API calls and provides convenient defaults | Fine-grained control of API parameters at a lower level |
| Trade-off | May generate multiple `s3api` calls internally. Faster but with fewer controls | Performs specific API calls precisely. More flexible for advanced use cases |
| Example commands | `cp`, `sync`, `ls`, `mb` | `copy-object`, `create-multipart-upload`, `complete-multipart-upload`, `abort-multipart-upload`, `list-buckets`, `get-bucket-location` |

The two sets can be used interchangeably. To upload a set of files from a local location to a bucket, prefer `aws s3 cp` or `aws s3 sync`; they handle copying large files and synchronizing source and destination directories.

### Example: Terminal Session

```console
$ aws configure get region
us-east-2

$ aws s3 ls
2021-04-20 10:41:08 notes-bucket

$ aws s3 mb s3://lab-bucket --region us-west-1
make_bucket: lab-bucket

$ aws s3api list-buckets --query 'Buckets[].Name'
[
    "lab-bucket",
    "notes-bucket"
]

$ aws s3api get-bucket-location --bucket lab-bucket
{  "LocationConstraint": "us-west-1"  }

$ aws s3api get-bucket-location --bucket notes-bucket
{  "LocationConstraint": null  }
```

What this example shows:

1. Checking the Region setting — `us-east-2`
2. Listing all buckets — one bucket
3. Creating a bucket in `us-west-1`
4. Using `s3api` to list bucket names — the output format follows the configured format (json, yaml, text)
5. Retrieving each bucket's location

If you do not specify a Region when creating a bucket, it is created in the default Region. **If you do not specify `LocationConstraint`, the bucket is created in the US East (N. Virginia) Region (`us-east-1`).** The `null` value for `notes-bucket` above means it is in `us-east-1`. The GetBucketLocation documentation states that buckets in `us-east-1` have a `LocationConstraint` of `null`.

> **Note**: this example uses `get-bucket-location` to check the Region, but the documentation says GetBucketLocation is no longer a best practice. It recommends the `HeadBucket` operation for finding a bucket's Region, and GetBucketLocation remains supported for backward compatibility.

> — Source: [CreateBucket API – LocationConstraint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html), [GetBucketLocation API](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLocation.html), [Using Amazon S3 in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3.html)

---

## 7. Using Amazon S3 with the AWS SDKs

Working with Amazon S3 through an AWS SDK takes five steps.

1. Configure the Amazon S3 settings for the SDK.
2. Define the dependencies.
3. Create an S3 client (service reference) to make service requests.
4. Perform operations.
5. Close the S3 client connection.

> Terminology: in AWS documentation, an Amazon S3 service reference is generally called a **service client**.

### 7.1 Step 1: Configure the Service

For the SDK and CLI to resolve endpoints and interact with the API, they need two kinds of information.

| Category | Contents |
|---|---|
| Configuration details | API version used, default Region for requests, response format, service-specific settings |
| Credentials | Sensitive information such as access keys and secret keys used to sign requests |

#### Credential provider chain 🆕

The precedence of ways to specify settings (operation parameters → environment variables → shared credentials file → config file) and the **credential provider chain** that finds credentials are different concepts. The chain is broader: it includes providers such as web identity, IAM Identity Center, containers (Amazon ECS and Amazon EKS), and IMDS (Amazon EC2 instance profile). The SDK checks the sources in a fixed order and stops once it finds valid credentials. When you use the standardized providers, the SDK automatically renews credentials when they expire. The provider list and the order are covered in detail in Module 4, Section 7.6, "Credential Precedence and the Credential Provider Chain".

Related environment variables:

- Credentials: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`
- Region: `AWS_REGION`

> IAM best practices recommend relying on temporary credentials instead of long-term credentials such as access keys. For human users it recommends IAM Identity Center, and applications that run on AWS compute services such as Amazon EC2 and AWS Lambda can receive the temporary credentials of an IAM role.

> — Source: [AWS SDKs and Tools standardized credential providers](https://docs.aws.amazon.com/sdkref/latest/guide/standardized-credentials.html), [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)

#### File locations

| File | Linux · macOS · Unix | Windows |
|---|---|---|
| Credentials (sensitive) | `~/.aws/credentials` | `C:\Users\USERNAME\.aws\credentials` |
| Config (profile settings such as Region) | `~/.aws/config` | `C:\Users\USERNAME\.aws\config` |

#### Example: `~/.aws/config`

```ini
[default]
region = us-east-2
output = json

[profile Beta]
region = us-west-2
output = json
s3 =
    max_concurrent_requests = 20
    max_queue_size = 10000
    multipart_threshold = 64MB
    multipart_chunksize = 16MB
    max_bandwidth = 50MB/s
```

With a large number of objects, you can speed up the copy process by increasing the number of threads (`max_concurrent_requests`), the chunk size (`multipart_chunksize`), or both.

> 🔄 For why a path-style setting such as `addressing_style = path` is not used here, see [Section 5.2](#52-path-style-urls).

### 7.2 Step 2: Define the Dependencies

Each AWS service has a service interface with a method for each operation in the service API.

- Python: import Boto3, which covers all services.
- Java and .NET: import only the specific service packages your application needs (avoiding dependency overload).

#### Java packages (AWS SDK for Java 2.x)

| Package | Purpose |
|---|---|
| `software.amazon.awssdk.services.s3` | API for creating an S3 client and performing bucket and object operations |
| `software.amazon.awssdk.services.s3.model` | Classes for building requests and handling responses |
| `software.amazon.awssdk.services.s3.S3Client` | Synchronous S3 client |
| `software.amazon.awssdk.services.s3.S3AsyncClient` | Asynchronous S3 client |

#### .NET namespaces

| Namespace | Purpose |
|---|---|
| `Amazon.S3` | Low-level implementation of the S3 REST API |
| `Amazon.S3.Model` | Classes for building and handling requests |
| `Amazon.S3.Transfer` | High-level API for transferring data |
| `Amazon.S3.Encryption` 🔄 | Encryption client. In AWS SDK for .NET V4 it was removed from the `AWSSDK.S3` package and moved to its own package, `Amazon.Extensions.S3.Encryption` |

> — Source: [Migrating to version 4 of the AWS SDK for .NET](https://docs.aws.amazon.com/sdk-for-net/v4/developer-guide/net-dg-v4.html)

#### Python packages

| Package | Purpose |
|---|---|
| `boto3.s3` | Low-level client representation of Amazon S3. Defines both the client API and the resource API |
| `boto3.s3.transfer` | File transfers |

### 7.3 Step 3: Create an S3 Client

To call the service through the API, you first create a client that references the S3 API. You can configure the client before creating it, but **once created it cannot be changed (it is immutable).**

#### Python (Boto3) 🔄

Boto3 provides a low-level **client** API and a high-level **resource** API.

> **Important**: the AWS Python SDK team **does not intend to add new features to the resources interface.** Existing interfaces continue to operate during boto3's lifecycle, but newer service features are available through the client interface.
>
> — Source: [Boto3 – Resources](https://docs.aws.amazon.com/boto3/latest/guide/resources.html)

Because newer service features are available through the client interface, new code is better written against the **client interface.**

```python
import boto3

# Recommended: the client interface
s3client = boto3.client('s3')

# The resource interface still works, but receives no new features
s3resource = boto3.resource('s3')
```

Creating a bucket with the client returns a dictionary; creating one with the resource API returns a bucket instance.

#### Example: Profile-Based Configuration and Bucket Creation (Python, client interface) 🔄

```python
import boto3

# --- Step 1: Create a profile-based session ---
# A session holds configuration state. Using one avoids hardcoding the Region
# and instead reads it from the profile.
session = boto3.session.Session(profile_name='staging')

# --- Step 2: Read the Region from the session ---
# The Region configured in the profile, used for CreateBucketConfiguration.
current_region = session.region_name

# --- Step 3: Create the S3 client from the session ---
# The client is immutable once created.
s3client = session.client('s3')

# --- Step 4: Create the bucket ---
# Without LocationConstraint the bucket is created in us-east-1,
# so it must be specified for any other Region.
s3client.create_bucket(
    Bucket='notes-bucket',
    CreateBucketConfiguration={
        'LocationConstraint': current_region
    }
)
```

#### Example: Configuring a Client and Creating a Bucket (Java 2.x) 🔄

> AWS SDK for Java 1.x reached end-of-support on December 31, 2025. New code uses 2.x. The following is AWS SDK for Java 2.x syntax, and the request object is also created with a builder.
>
> — Source: [AWS SDK for Java 1.x Developer Guide – Getting Started](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/getting-started.html)

```java
import software.amazon.awssdk.auth.credentials.ProfileCredentialsProvider;
import software.amazon.awssdk.regions.Region;
import software.amazon.awssdk.services.s3.S3Client;
import software.amazon.awssdk.services.s3.model.CreateBucketRequest;

// Configure the Region
Region region = Region.US_WEST_2;

// Configure and build the S3 client with the builder.
// The credentials provider is based on an AWS configuration profile.
S3Client s3Client = S3Client.builder()
        .region(region)
        .credentialsProvider(ProfileCredentialsProvider.create("profile_name"))
        .build();

// Create the bucket - in v2 the request object is also built with a builder.
s3Client.createBucket(CreateBucketRequest.builder()
        .bucket(bucketName)
        .build());
```

#### Example: Configuring a Client and Listing Buckets (.NET)

```csharp
CredentialProfile basicProfile;
AWSCredentials awsCredentials;
var sharedFile = new SharedCredentialsFile();

if (sharedFile.TryGetProfile("basic_profile", out basicProfile) &&
    AWSCredentialsFactory.TryGetAWSCredentials(basicProfile, sharedFile, out awsCredentials))
{
    // Create an S3 client with credentials read from the profile,
    // then count and list the buckets.
    using (var client = new AmazonS3Client(awsCredentials, basicProfile.Region))
    {
        var response = await client.ListBucketsAsync();
        Console.WriteLine($"Number of buckets: {response.Buckets.Count}");
    }
}
```

> **Security note**: IAM best practices recommend temporary credentials instead of long-term credentials (access keys); see [Section 7.1](#71-step-1-configure-the-service). The example above reads credentials from a shared profile, and in production you should use IAM roles or IAM Identity Center.

### 7.4 Step 4: Perform Operations

The SDKs hide most of the detail of API calls, but it is important to understand the kind of information requests and responses carry. Headers associate metadata with API requests and responses.

#### Request: PutObject storing `my-image.jpg` in `notes-bucket`

```http
PUT /my-image.jpg HTTP/1.1
Host: notes-bucket.s3.<Region>.amazonaws.com
Date: Wed, 12 Oct 2020 17:50:00 GMT
Authorization: authorization string
Content-Type: text/plain
Content-Length: 11434
x-amz-meta-author: Janet
Expect: 100-continue

[11434 bytes of object data]
```

- Operation: `PUT` / resource path: `/my-image.jpg`
- `Host`: the virtual-hosted-style URL
- `x-amz-meta-author`: user-defined metadata
- `Expect: 100-continue`: do not send the request body until the server acknowledges

#### Response: PutObject response for a versioning-enabled bucket

```http
HTTP/1.1 100 Continue
HTTP/1.1 200 OK
x-amz-id-2: LriYPLdmOdA...
x-amz-request-id: 0A49CE4060975EAC
x-amz-version-id: 43jfkodU8...
Date: Wed, 12 Oct 2020 17:50:00 GMT
ETag: "fbac..."
Content-Length: 0
Connection: close
Server: AmazonS3
```

#### Key response headers

| Header | Purpose |
|---|---|
| `ETag` | An entity tag that represents a specific version of the object. It changes only when the object's contents change, not its metadata. It might or might not be an MD5 digest (the ETag of an object created by multipart upload, or encrypted with SSE-C or SSE-KMS, is not). To complete a multipart upload you must include each part's part number and ETag in the `CompleteMultipartUpload` request, which is a separate API call from the part uploads |
| `x-amz-request-id`, `x-amz-id-2` | Included in most S3 responses. AWS uses the two values together to troubleshoot problems, so they are useful when working with AWS Support |
| `x-amz-version-id` | The version ID of an object uploaded to a versioning-enabled bucket |
| `Connection` | Whether the connection is closed |

> — Source: [Common request headers](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTCommonRequestHeaders.html), [Common response headers](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTCommonResponseHeaders.html), [CompleteMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CompleteMultipartUpload.html)

### 7.5 Step 5: Close the S3 Client Connection

`close()` closes a service client and releases the resources that client was using. The AWS SDK for Java 2.x documentation advises reusing one service client for many API calls over the life of an application, and calling `close()` when a client is used only once or is no longer needed, so that resources such as threads are released. Service clients implement `AutoCloseable`, so a one-off call can create the client in a try-with-resources statement.

How other SDKs, such as Python and .NET, clean up clients was not confirmed in their documentation (see [Section 8.5](#85-items-that-could-not-be-verified)).

> — Source: [Making AWS service requests using the AWS SDK for Java 2.x](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/work-witih-clients.html), [Best practices for using the AWS SDK for Java 2.x](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/best-practices.html)
---

## 8. Changes from the Courseware

Since learners may have the official courseware in front of them, this section gathers in one place where this material diverges from it. The evidence behind every item marked new or corrected in the sections above is here.

### 8.1 Differences from the Courseware

| Item | Courseware states | Verified content | Source |
|---|---|---|---|
| Allowed characters in bucket names | "must use only lowercase letters, numbers, and hyphens (-)" | Periods (`.`) are also allowed. There are SSL wildcard certificate matching and Transfer Acceleration constraints, and the documentation does not recommend names with periods for uses other than static website hosting | [Bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html) |
| Access point attachment | First paragraph of the instructor notes: "not attached to a bucket" (contradicts the later part of the same notes and the answer to knowledge check 6) | Access points **are attached** to a data source | [Access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html) |

### 8.2 Where Behavior or Defaults Changed

| Item | Courseware states | Current | Source |
|---|---|---|---|
| Documentation link path | `/AmazonS3/latest/dev/BucketRestrictions.html` (older path) | This path returns HTTP 301 and then arrives at `/AmazonS3/latest/userguide/BucketRestrictions.html` (200). The current documentation uses the `userguide` path, and the bucket naming rules are in `bucketnamingrules.html` | [Bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html) |
| .NET encryption client namespace | The ".NET namespaces" list on slide 24 gives `Amazon.S3.Encryption - encryption client` | In AWS SDK for .NET V4, the S3 encryption client in this namespace was removed from the `AWSSDK.S3` package and moved to its own NuGet package, `Amazon.Extensions.S3.Encryption` | [.NET V4 migration](https://docs.aws.amazon.com/sdk-for-net/v4/developer-guide/net-dg-v4.html) |

### 8.3 Discouraged or End-of-Support Items

| Item | Status | Replacement | Source |
|---|---|---|---|
| AWS SDK for Java 1.x (including the courseware Java example code) | **Reached end-of-support on December 31, 2025**. The courseware example declares `S3Client s3 = S3Client.builder()...` and then calls `s3Client.createBucket(new CreateBucketRequest(bucketName))`. The variable name does not match, and v2 builder syntax is mixed with v1 request construction, so this material uses v2 syntax throughout (`CreateBucketRequest.builder().bucket(...).build()`) | AWS SDK for Java 2.x (`software.amazon.awssdk`) | [Java SDK 1.x end-of-support](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/getting-started.html) |
| Boto3 resources interface (`boto3.resource`) | No new features planned. Existing interfaces continue to operate | Client interface (`boto3.client`) | [Boto3 Resources](https://docs.aws.amazon.com/boto3/latest/guide/resources.html) |
| Path-style URLs (`addressing_style = path`) | Currently supported in all Regions. The deprecation was delayed by the September 23, 2020 update. Avoid for web content accessed from a browser | Virtual-hosted style (the SDK default) | [Virtual hosting](https://docs.aws.amazon.com/AmazonS3/latest/userguide/VirtualHosting.html) |
| `get-bucket-location` (GetBucketLocation) | No longer a best practice. Still supported for backward compatibility | `HeadBucket` operation | [GetBucketLocation API](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLocation.html) |
| `Authorization` header example in Signature Version 2 form | Most Regions support only Signature Version 4, and Signature Version 2 is being turned off (deprecated). The documentation does not state an end date | Signature Version 4 (the SDK default) | [Specifying the signature version](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/specify-signature-version.html) |

### 8.4 What This Material Adds

Each item was added because it is needed to understand S3 at a practical level.

| Added item | Why it was added | Source |
|---|---|---|
| S3 Glacier Instant Retrieval | Added for archive data that still needs millisecond retrieval. For archives accessed once a quarter | [Storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html) |
| S3 Express One Zone | An option for latency-sensitive workloads, so we added it. Single AZ, single-digit millisecond, directory buckets only | [Storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html) |
| Availability by storage class | The courseware presents "99.99% availability" as a single value for all of S3. The documentation describes different designed availability per class (99.5% to 99.99%), so we added it. Durability is the same 99.999999999% for every class except Reduced Redundancy Storage (99.99%) | [Comparing storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html) |
| Reduced Redundancy Storage | It remains in the storage class list, so you need to know its status. The documentation recommends not using it and says S3 Standard is more cost-effective | [Storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html) |
| Strong read-after-write consistency | The courseware states only "read-after-write consistency". The documentation describes strong consistency for object `PUT` and `DELETE` together with eventual consistency for bucket configuration, so we added it | [Consistency model](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) |
| ACLs disabled by default and Object Ownership | The courseware describes ACLs as legacy and recommends IAM and bucket policies. You also need to know that ACLs are disabled by default on new buckets and the three Object Ownership settings | [Object Ownership](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html) |
| Automatic default encryption | The courseware lists only "default encryption" as a security characteristic. Since January 5, 2023, SSE-S3 (AES-256) is applied automatically to all new objects at no additional cost and with no performance impact, so we added it | [Default encryption FAQ](https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-encryption-faq.html) |
| Bucket name uniqueness per partition | The courseware states "unique across all of Amazon S3". The scope is a partition (`aws`, `aws-cn`, `aws-us-gov`, `aws-eusc`), so we added it | [General purpose bucket namespaces](https://docs.aws.amazon.com/AmazonS3/latest/userguide/gpbucketnamespaces.html) |
| Credential provider chain | The courseware presents only a four-step precedence. The chain also includes IAM Identity Center, container credentials (ECS/EKS), and IMDS (EC2 instance profile), so we added it. The provider list is covered in Module 4, Section 7.6 | [Standardized credential providers](https://docs.aws.amazon.com/sdkref/latest/guide/standardized-credentials.html) |
| Website endpoint formats and limits | The courseware shows only the hyphen form. There are two forms depending on the Region (hyphen and dot), and HTTPS and access points are not supported, so we added it | [Website endpoints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteEndpoints.html) |
| Account regional namespace | The documentation recommends it as a way to avoid the problem of another account re-creating a bucket name you deleted, so we added it. A reserved namespace only your account can create buckets in (`-an` suffix) | [General purpose bucket namespaces](https://docs.aws.amazon.com/AmazonS3/latest/userguide/gpbucketnamespaces.html) |
| Conditional requests | A way to handle last-writer-wins contention without application code, so we added it. Conditional reads, writes, and deletes, no additional charge | [Conditional requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-requests.html) |
| Expanded event notification types | Knowing only four event types misses lifecycle deletes and more, so we added them. Multipart upload, lifecycle, Intelligent-Tiering, tagging, annotation, ACL, and retention events | [Event types](https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html) |
| Access point targets | Access points also attach to targets beyond buckets, so we added them. FSx for NetApp ONTAP and OpenZFS volumes, and Amazon S3 recovery points in AWS Backup | [Access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html) |
| Tagging a bucket at creation | Tagging at creation and its permission and conditions are needed in practice, so we added them. Requires `s3:TagResource`, and tag conditions apply after ABAC is enabled | [CreateBucket API](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html) |

### 8.5 Items That Could Not Be Verified

Recorded honestly. Confirm these before stating them definitively in class.

| Item | Status |
|---|---|
| Detailed file storage list | The courseware gives two different file-storage lists (one is EFS Standard, EFS Infrequent Access, FSx for Lustre, FSx for NetApp ONTAP, FSx for OpenZFS; the other is EFS, FSx for Windows File Server, FSx for Lustre). This document keeps only the service names and omits the detailed class list. That EFS and the four FSx file systems (Lustre, NetApp ONTAP, OpenZFS, Windows File Server) exist as services was confirmed in the AWS overview documentation, but the detailed EFS storage class list was not confirmed. Separate verification against the EFS documentation is needed |
| Client `close()` in Section 7.5 | The AWS SDK for Java 2.x documentation was used to confirm how to close a client, and the text is limited to that scope. How other SDKs such as Python and .NET clean up clients, and the instructor note that "in most cases the SDK cleans up clients automatically, so an explicit close is not required," were not confirmed in official documentation, so the text does not state them. Separate verification against each SDK's documentation is needed |
