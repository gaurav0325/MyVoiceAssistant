import yt_dlp
from typing import Dict, List, Optional
import json


class YouTubeHandler:
    """Handler for YouTube operations"""

    @staticmethod
    async def get_video_info(url: str) -> Dict[str, any]:
        """
        Get information about a YouTube video.

        Args:
            url: YouTube video URL

        Returns:
            Dictionary with video information
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)

                return {
                    "title": info.get('title', ''),
                    "description": info.get('description', ''),
                    "duration": info.get('duration', 0),
                    "uploader": info.get('uploader', ''),
                    "upload_date": info.get('upload_date', ''),
                    "view_count": info.get('view_count', 0),
                    "like_count": info.get('like_count', 0),
                    "thumbnail": info.get('thumbnail', ''),
                    "url": url,
                    "video_id": info.get('id', ''),
                    "categories": info.get('categories', []),
                    "tags": info.get('tags', [])
                }
        except Exception as e:
            raise Exception(f"Failed to fetch video info: {str(e)}")

    @staticmethod
    async def get_playlist_info(url: str) -> Dict[str, any]:
        """
        Get information about a YouTube playlist.

        Args:
            url: YouTube playlist URL

        Returns:
            Dictionary with playlist information
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': True,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)

                videos = []
                if 'entries' in info:
                    for entry in info['entries']:
                        videos.append({
                            "title": entry.get('title', ''),
                            "video_id": entry.get('id', ''),
                            "url": f"https://www.youtube.com/watch?v={entry.get('id', '')}",
                            "duration": entry.get('duration', 0)
                        })

                return {
                    "title": info.get('title', ''),
                    "playlist_id": info.get('id', ''),
                    "uploader": info.get('uploader', ''),
                    "video_count": len(videos),
                    "videos": videos,
                    "url": url
                }
        except Exception as e:
            raise Exception(f"Failed to fetch playlist info: {str(e)}")

    @staticmethod
    async def search_videos(query: str, max_results: int = 10) -> List[Dict[str, any]]:
        """
        Search for YouTube videos.

        Args:
            query: Search query
            max_results: Maximum number of results to return

        Returns:
            List of video information dictionaries
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': True,
            'default_search': 'ytsearch',
        }

        try:
            search_query = f"ytsearch{max_results}:{query}"

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(search_query, download=False)

                results = []
                if 'entries' in info:
                    for entry in info['entries']:
                        results.append({
                            "title": entry.get('title', ''),
                            "video_id": entry.get('id', ''),
                            "url": entry.get('url', ''),
                            "duration": entry.get('duration', 0),
                            "uploader": entry.get('uploader', ''),
                            "view_count": entry.get('view_count', 0),
                            "thumbnail": entry.get('thumbnail', '')
                        })

                return results
        except Exception as e:
            raise Exception(f"Failed to search videos: {str(e)}")

    @staticmethod
    async def get_video_captions(url: str, language: str = 'en') -> Optional[str]:
        """
        Get captions/subtitles for a YouTube video.

        Args:
            url: YouTube video URL
            language: Language code for captions (default: 'en')

        Returns:
            Captions text or None if not available
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'writesubtitles': True,
            'subtitleslangs': [language],
            'skip_download': True,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)

                subtitles = info.get('subtitles', {})
                if language in subtitles:
                    # Note: This returns subtitle information, not the actual text
                    # For full implementation, you'd need to download and parse the subtitle file
                    return f"Subtitles available in {language}"

                return None
        except Exception as e:
            raise Exception(f"Failed to fetch captions: {str(e)}")

    @staticmethod
    async def extract_audio_url(url: str) -> Dict[str, any]:
        """
        Extract audio stream URL from a YouTube video.

        Args:
            url: YouTube video URL

        Returns:
            Dictionary with audio information
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'format': 'bestaudio/best',
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)

                return {
                    "title": info.get('title', ''),
                    "audio_url": info.get('url', ''),
                    "ext": info.get('ext', ''),
                    "filesize": info.get('filesize', 0)
                }
        except Exception as e:
            raise Exception(f"Failed to extract audio URL: {str(e)}")

    @staticmethod
    def validate_url(url: str) -> bool:
        """
        Validate if a URL is a valid YouTube URL.

        Args:
            url: URL to validate

        Returns:
            True if valid YouTube URL, False otherwise
        """
        youtube_domains = [
            'youtube.com',
            'www.youtube.com',
            'youtu.be',
            'm.youtube.com'
        ]

        return any(domain in url for domain in youtube_domains)
