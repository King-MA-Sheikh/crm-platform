-- ============================================================
-- Internal Enterprise CRM Platform — reference schema (MySQL 8)
-- ============================================================

-- --------------------------------------------------------------
-- Django's built-in user table (reference only)
-- --------------------------------------------------------------
CREATE TABLE IF NOT EXISTS `auth_user` (
    `id`            INT AUTO_INCREMENT PRIMARY KEY,
    `password`      VARCHAR(128) NOT NULL,
    `last_login`    DATETIME(6) NULL,
    `is_superuser`  BOOLEAN NOT NULL DEFAULT FALSE,
    `username`      VARCHAR(150) NOT NULL UNIQUE,
    `first_name`    VARCHAR(150) NOT NULL DEFAULT '',
    `last_name`     VARCHAR(150) NOT NULL DEFAULT '',
    `email`         VARCHAR(254) NOT NULL DEFAULT '',
    `is_staff`      BOOLEAN NOT NULL DEFAULT FALSE,
    `is_active`     BOOLEAN NOT NULL DEFAULT TRUE,
    `date_joined`   DATETIME(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------------
-- apps.authentication — employee identity + product authorizations
-- --------------------------------------------------------------
CREATE TABLE `authentication_employeeprofile` (
    `id`                    INT AUTO_INCREMENT PRIMARY KEY,
    `user_id`               INT NOT NULL UNIQUE,
    `role`                  VARCHAR(20) NOT NULL DEFAULT 'agent',
    `authorized_products`   JSON NOT NULL,
    `idp_subject`           VARCHAR(255) NOT NULL UNIQUE,
    `last_login_at`         DATETIME(6) NULL,
    CONSTRAINT `fk_employeeprofile_user`
        FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------------
-- apps.edupulse — Subscription Plans, Message Templates
-- --------------------------------------------------------------
CREATE TABLE `edupulse_subscriptionplan` (
    `id`             INT AUTO_INCREMENT PRIMARY KEY,
    `name`           VARCHAR(150) NOT NULL,
    `price`          DECIMAL(10, 2) NOT NULL,
    `billing_cycle`  VARCHAR(20) NOT NULL DEFAULT 'monthly',
    `features`       JSON NOT NULL,
    `created_at`     DATETIME(6) NOT NULL,
    `updated_at`     DATETIME(6) NOT NULL,
    INDEX `idx_subscriptionplan_name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `edupulse_messagetemplate` (
    `id`             INT AUTO_INCREMENT PRIMARY KEY,
    `name`           VARCHAR(150) NOT NULL,
    `channel`        VARCHAR(20) NOT NULL,
    `configuration`  JSON NOT NULL,
    `created_at`     DATETIME(6) NOT NULL,
    `updated_at`     DATETIME(6) NOT NULL,
    INDEX `idx_messagetemplate_name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------------
-- apps.cloudmetric — Client Sites
-- --------------------------------------------------------------
CREATE TABLE `cloudmetric_clientsite` (
    `id`                    INT AUTO_INCREMENT PRIMARY KEY,
    `domain_name`           VARCHAR(255) NOT NULL UNIQUE,
    `api_key`               VARCHAR(64) NOT NULL,
    `status`                VARCHAR(20) NOT NULL DEFAULT 'pending',
    `daily_request_quota`   INT UNSIGNED NOT NULL DEFAULT 10000,
    `created_at`            DATETIME(6) NOT NULL,
    `updated_at`            DATETIME(6) NOT NULL,
    INDEX `idx_clientsite_domain` (`domain_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
