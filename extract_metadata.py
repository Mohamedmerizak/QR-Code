#!/usr/bin/env python3
import struct
import os

video_path = "/vercel/sandbox/uploads/FDownloader.Net_AQNJPJXeHMiGRvGATqG97JXTsa09ZK3spuY1GEU4jdENR3ALZpxrfnXoCm4CjU6LW7AUGvJMSqX3O5YKAZuK1i3W9-WmD7T72YS_3Uu5PEsQXA_720p_(HD).mp4"

print("=" * 80)
print("VIDEO FILE ANALYSIS")
print("=" * 80)

# Analyze filename
filename = os.path.basename(video_path)
print(f"\n📁 FILENAME: {filename}")
print(f"   File size: {os.path.getsize(video_path):,} bytes")

# Check if it's from FDownloader.Net
if "FDownloader.Net" in filename:
    print("\n🔍 SOURCE INDICATOR:")
    print("   ⚠️  Downloaded via: FDownloader.Net (third-party downloader)")
    print("   This is a download tool, not the original source")

# Extract potential video ID from filename
parts = filename.replace("FDownloader.Net_", "").split("_")
if len(parts) > 0:
    potential_id = parts[0]
    print(f"\n🆔 POTENTIAL VIDEO ID: {potential_id}")
    print("   This appears to be a social media video identifier")

# Read MP4 atoms/boxes to find metadata
print("\n📦 MP4 CONTAINER ANALYSIS:")
try:
    with open(video_path, 'rb') as f:
        # Read first 8KB to find atoms
        data = f.read(8192)
        
        # Look for common MP4 atoms
        atoms_found = []
        for atom in [b'ftyp', b'moov', b'mdat', b'meta', b'udta']:
            if atom in data:
                atoms_found.append(atom.decode('latin-1'))
        
        print(f"   Found atoms: {', '.join(atoms_found)}")
        
        # Try to find ftyp (file type) box
        if b'ftyp' in data:
            ftyp_pos = data.find(b'ftyp')
            if ftyp_pos > 0:
                brand = data[ftyp_pos+4:ftyp_pos+8].decode('latin-1', errors='ignore')
                print(f"   File brand: {brand}")
        
        # Look for metadata strings
        f.seek(0)
        chunk = f.read(1024 * 100)  # Read first 100KB
        
        # Search for common platform indicators
        platforms = {
            b'instagram': 'Instagram',
            b'facebook': 'Facebook', 
            b'tiktok': 'TikTok',
            b'youtube': 'YouTube',
            b'twitter': 'Twitter/X',
            b'snapchat': 'Snapchat',
            b'whatsapp': 'WhatsApp'
        }
        
        found_platforms = []
        for key, name in platforms.items():
            if key in chunk.lower():
                found_platforms.append(name)
        
        if found_platforms:
            print(f"\n🎯 PLATFORM INDICATORS FOUND: {', '.join(set(found_platforms))}")
        
        # Look for URLs in metadata
        if b'http' in chunk:
            print("\n🔗 URL FRAGMENTS DETECTED IN METADATA")
            # Try to extract URL-like strings
            chunk_str = chunk.decode('latin-1', errors='ignore')
            if 'instagram.com' in chunk_str.lower():
                print("   ✓ Instagram URL detected")
            if 'facebook.com' in chunk_str.lower() or 'fb.com' in chunk_str.lower():
                print("   ✓ Facebook URL detected")
            if 'tiktok.com' in chunk_str.lower():
                print("   ✓ TikTok URL detected")

except Exception as e:
    print(f"   Error reading file: {e}")

print("\n" + "=" * 80)
print("CONCLUSION:")
print("=" * 80)
print("""
Based on the filename pattern, this video was downloaded using FDownloader.Net,
which is a third-party download service for social media videos.

The long alphanumeric string in the filename appears to be a video identifier
from a social media platform (likely Instagram, Facebook, or TikTok based on
the ID format).

To find the OFFICIAL SOURCE, you would need to:
1. Search for the video ID on the suspected platform
2. Check your browser history for the original URL
3. Use reverse image/video search tools
4. Check the download history in FDownloader.Net if still accessible
""")
