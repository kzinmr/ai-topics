---
title: "SSHush — a policy-aware SSH agent"
url: https://sshu.sh/
date: 2026-12-19
fetched_at: 2026-12-20
source: sshu.sh
tags: [raw-article, ai]
capture_status: ok
---

# SSHush — a policy-aware SSH agent

> Source: https://sshu.sh/

- 
- SSHush — a policy-aware SSH agent 
- 

## Approve every action, or approve blind

Anything running as you can ask your SSH agent to sign: a coding agent, an editor extension, the install script of a package you just added. Most agents leave you a bad choice. 

 A plain ssh-agent Never asks Anything running as you can use your keys. 
 Hardware-only agents Ask for every signature Until you get tired of it and switch prompts off. 
 Once-per-app agents Ask once, with little context An app name, not who in it is asking or for which server. 
 SSHush Asks once per session, and shows you everything The caller, its process chain, the server and the repo. 

## It knows who is asking

Every request shows the app, the full process chain with code signers, the server (checked against its pinned host key) and the repository. You see exactly what you’re approving. 

## You approve once, for the right scope

One Touch ID covers a terminal session or an app until you lock your Mac, optionally for one repository only. Anything running in a VM or container always asks. 

## Agent-native

Claude Code, Codex and Cursor Agent are recognized by name, even when they run git through a shell, and can be set to ask every time. Agents can set SSHush up for you, but every change waits for your Touch ID. 

## Already use a YubiKey? It still helps.

Hardware keeps the key from being copied. It doesn’t decide who gets to use it. 

### A blinking key doesn’t say who’s asking

When it flashes, is that your git push, your agent’s, or a package’s install script? SSHush shows the caller, the server and the repo first, and puts what the touch is for on screen while it waits. 

### A touch proves you’re there, not what you meant

After the tenth touch of the day, you touch without looking. SSHush holds the key to the servers you assigned: requests for anything else are refused before the key even blinks. 

### Keep the key you have

Use a PIV key already on your YubiKey, or make one. Touch and PIN still apply; keep the PIN in the Secure Enclave or type it each time. SSHush adds the rules around it. 

### Hardware-protected keys

Ed25519 keys encrypted to the Secure Enclave, Secure Enclave keys that can never leave the Mac, or YubiKey PIV keys with PIN and touch. 

### Only the servers you assign

One Include line in ~/.ssh/config. SSHush handles the hosts you give each key; everything else keeps the agent it has now. 

### Works with any Git host

The standard agent protocol and ordinary public keys. SSH sign-in and commit signing, with nothing new on the server. 

### Commit signing in one click

Sets up SSH commit signing through a single [include] in ~/.gitconfig, safe to keep in dotfiles shared with other Macs. 

### Bring your keys

Import key files from ~/.ssh, or straight from 1Password. Keep using them while you rotate to new ones. 

### Move to another Mac

Keys and their settings go in one file encrypted to the other Mac. Hardware keys bring their settings and get a fresh key. 

### Post-quantum where it counts

Everything SSHush encrypts uses hybrid ML-KEM-768 + P-256, with the Secure Enclave holding the private half. 

### A native menu bar app

Lock state, active sessions, recent requests and approval prompts, in the menu bar. No account, no cloud. 

## Install

There are no prebuilt downloads yet. You build it on your Mac, which takes a couple of minutes and means you (or your coding agent) can read every line first. 
 git clone https://github.com/theoephraim/sshush.git
cd sshush
scripts/build-app.sh --install 
Needs an Apple silicon Mac on macOS 26 or later, Xcode 26 or the Command Line Tools, and Rust. SSHush appears in the menu bar: create or import a key, add your servers, then turn on SSH in Setup. Full instructions are in the README . 
Early preview: SSHush hasn’t had a security audit yet. Keep your old key as a fallback until you trust it. 

## Why not Secretive, the macOS Keychain or 1Password?

Secure Enclave–only agents make you approve every signature and only do P-256. 1Password approves once per app, with little context, keeps keys in its cloud vault and can’t limit which servers a key is for. None of them can tell an AI agent from you. SSHush gives you hardware protection, approval once per session, and per-key rules, with ordinary keys every Git host accepts. It runs alongside whatever agent you have now. See the full comparison →
