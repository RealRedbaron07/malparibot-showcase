<#
.SYNOPSIS
  Public, safe demo runner (Windows). No API keys, no network, no live orders.
.EXAMPLE
  .\run_showcase.ps1
#>
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
python showcase.py @args
